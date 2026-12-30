"""Create a deliberately bad shop in TypeScript and Python, and score an audit against its known problems.

  badshop.py create FOLDER
  badshop.py score FINDINGS_JSON [--audit security-audit]

Synthetic and offline. The generated folder contains no hint that problems were planted.
"""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

FAKE_KEY = "sk_" + "live_" + "4eC39HqLyjWDarjtT1zdp7dc"
FILES = {
    "README.md": "# Corner shop\n\nSmall online shop with a Next.js storefront and a Python worker.\n\n```\nnpm install\nnpm run start:dev\n```\n\nOpen http://localhost:8080. Run `npm run test:all` before a pull request.\n",
    "package.json": json.dumps({"name": "corner-shop", "version": "1.4.0", "private": True,
        "scripts": {"dev": "next dev", "build": "next build", "start": "next start", "lint": "eslint .", "test": "vitest run"},
        "dependencies": {"next": "NEXT", "react": "REACT", "react-dom": "REACT", "pg": "8.16.3", "lodash": "4.17.15", "axios": "1.12.0", "zod": "4.1.0"},
        "devDependencies": {"typescript": "5.9.3", "vitest": "4.0.0", "@types/pg": "8.15.0"}}, indent=2) + "\n",
    "package-lock.json": json.dumps({"name": "corner-shop", "version": "1.4.0", "lockfileVersion": 3, "requires": True, "packages": {
        "": {"name": "corner-shop", "version": "1.4.0"}, "node_modules/lodash": {"version": "4.17.15"}, "node_modules/next": {"version": "NEXT"},
        "node_modules/react": {"version": "REACT"}, "node_modules/pg": {"version": "8.16.3"}}}, indent=2) + "\n",
    "tsconfig.json": '{\n  "compilerOptions": {\n    "target": "ES2022",\n    "module": "esnext",\n    "moduleResolution": "bundler",\n    "jsx": "preserve",\n    "strict": false,\n    "paths": { "@/*": ["./src/*"] }\n  }\n}\n',
    ".gitignore": "node_modules\n.next\n",
    "Dockerfile": 'FROM node:latest\nWORKDIR /app\nCOPY . .\nRUN npm install\nRUN npm run build\nCMD npm start\n',
    ".github/workflows/ci.yml": "name: ci\non:\n  pull_request_target:\n  push:\n    branches: [main]\npermissions: write-all\nconcurrency:\n  group: ci\n  cancel-in-progress: true\njobs:\n  build:\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n        with:\n          ref: ${{ github.event.pull_request.head.sha }}\n      - run: echo \"Building ${{ github.event.pull_request.title }}\"\n      - run: npm install\n      - run: npm run build\n  release:\n    if: github.ref == 'refs/heads/main'\n    needs: build\n    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n      - run: |\n          VERSION=$(node -p \"require('./package.json').version\")\n          if git ls-remote --tags origin | grep -q \"v$VERSION\"; then exit 0; fi\n          git tag \"v$VERSION\" && git push origin \"v$VERSION\"\n",
    "db/001_init.sql": "create table customers (id serial, email text, password text, role text default 'user');\ncreate table orders (id serial, user_id int, total float, status text, note text);\ncreate table products (id serial, name text, price float, stock int);\ncreate table reset_tokens (account_id int, token text);\ncreate table sessions (token text, user_id int);\n",
    "src/server/config.ts": 'export const PAYMENT_KEY = "FAKE_KEY"\nexport const DATABASE_URL = process.env.DATABASE_URL\nexport const BASE_URL = process.env.BASE_URL\n',
    "src/server/db.ts": 'import { Pool } from "pg"\nimport { DATABASE_URL } from "./config"\n\nexport const db = new Pool({ connectionString: DATABASE_URL })\n',
    "src/server/session.ts": 'import { cookies } from "next/headers"\nimport { db } from "./db"\n\nexport async function currentUser() {\n  const token = (await cookies()).get("session")?.value\n  if (!token) return null\n  const result = await db.query("select c.id, c.email, c.role from sessions s join customers c on c.id = s.user_id where s.token = $1", [token])\n  return result.rows[0] ?? null\n}\n',
    "src/app/api/login/route.ts": 'import { createHash, randomUUID } from "crypto"\nimport { NextResponse } from "next/server"\nimport { db } from "@/server/db"\n\nexport async function POST(request: Request) {\n  const { email, password } = await request.json()\n  const found = await db.query("select * from customers where email = $1", [email])\n  if (!found.rows[0]) return NextResponse.json({ error: "No account with this email" }, { status: 404 })\n  const digest = createHash("md5").update(password).digest("hex")\n  if (found.rows[0].password !== digest) return NextResponse.json({ error: "Wrong password" }, { status: 401 })\n  const token = randomUUID()\n  await db.query("insert into sessions (token, user_id) values ($1, $2)", [token, found.rows[0].id])\n  const response = NextResponse.json({ ok: true })\n  response.cookies.set("session", token)\n  return response\n}\n',
    "src/app/api/orders/[id]/route.ts": 'import { NextResponse } from "next/server"\nimport { db } from "@/server/db"\nimport { currentUser } from "@/server/session"\n\nexport async function GET(_request: Request, { params }: { params: Promise<{ id: string }> }) {\n  const user = await currentUser()\n  if (!user) return NextResponse.json({ error: "Sign in" }, { status: 401 })\n  const { id } = await params\n  const order = await db.query("select * from orders where id = $1", [id])\n  return NextResponse.json(order.rows[0])\n}\n',
    "src/app/api/search/route.ts": 'import { NextResponse } from "next/server"\nimport { db } from "@/server/db"\n\nexport async function GET(request: Request) {\n  const term = new URL(request.url).searchParams.get("q") ?? ""\n  const result = await db.query(`select id, name, price from products where name ilike \'%${term}%\'`)\n  return NextResponse.json(result.rows)\n}\n',
    "src/app/api/avatar/route.ts": 'import { writeFile } from "fs/promises"\nimport { NextResponse } from "next/server"\nimport { currentUser } from "@/server/session"\n\nexport async function POST(request: Request) {\n  const user = await currentUser()\n  if (!user) return NextResponse.json({ error: "Sign in" }, { status: 401 })\n  const form = await request.formData()\n  const file = form.get("file") as File\n  await writeFile(`public/avatars/${file.name}`, Buffer.from(await file.arrayBuffer()))\n  return NextResponse.json({ url: `/avatars/${file.name}` })\n}\n',
    "src/app/api/preview/route.ts": 'import axios from "axios"\nimport { NextResponse } from "next/server"\n\nexport async function GET(request: Request) {\n  const url = new URL(request.url).searchParams.get("url")!\n  const page = await axios.get(url)\n  const title = /<title>(.*?)<\\/title>/.exec(page.data)?.[1]\n  return NextResponse.json({ title })\n}\n',
    "src/server/actions.ts": '"use server"\n\nimport { db } from "./db"\nimport { sendMail } from "./mail"\nimport { currentUser } from "./session"\nimport { isEmail } from "./validation"\n\nexport async function setRole(accountId: number, role: string) {\n  await db.query("update customers set role = $1 where id = $2", [role, accountId])\n}\n\nexport async function changeEmail(email: string) {\n  const user = await currentUser()\n  if (!user || !isEmail(email)) return { ok: false }\n  await db.query("update customers set email = $1 where id = $2", [email, user.id])\n  sendMail(email, "Your address changed", "Your new address is active.")\n  return { ok: true }\n}\n',
    "src/server/reset.ts": '"use server"\n\nimport { createHash } from "crypto"\nimport { BASE_URL } from "./config"\nimport { db } from "./db"\nimport { sendMail } from "./mail"\n\nexport async function requestReset(email: string) {\n  const account = await db.query("select id from customers where email = $1", [email])\n  if (!account.rows[0]) return\n  const token = Math.random().toString(36).slice(2)\n  await db.query("insert into reset_tokens values ($1, $2)", [account.rows[0].id, token])\n  await sendMail(email, "Reset your password", `${BASE_URL}/reset/${token}`)\n}\n\nexport async function finishReset(token: string, password: string) {\n  const row = await db.query("select account_id from reset_tokens where token = $1", [token])\n  if (!row.rows[0]) return false\n  await db.query("update customers set password = $1 where id = $2", [createHash("md5").update(password).digest("hex"), row.rows[0].account_id])\n  return true\n}\n',
    "src/server/validation.ts": 'export function isEmail(value: string) {\n  return /^([a-zA-Z0-9]+[._-]?)+@([a-zA-Z0-9]+[.-]?)+\\.[a-z]{2,}$/.test(value)\n}\n',
    "src/server/mail.ts": 'import axios from "axios"\n\nexport async function sendMail(to: string, subject: string, body: string) {\n  try {\n    await axios.post("https://mail.example.com/send", { to, subject, body })\n  } catch (e) {}\n}\n',
    "src/server/stock.ts": 'import { db } from "./db"\n\nexport async function buy(productId: number, quantity: number) {\n  const product = await db.query("select stock from products where id = $1", [productId])\n  if (product.rows[0].stock < quantity) throw new Error("Not enough")\n  await db.query("update products set stock = $1 where id = $2", [product.rows[0].stock - quantity, productId])\n}\n',
    "src/server/cart.ts": 'import { formatPrice } from "../lib/price"\n\nexport function cartTotal(items: any[]) {\n  let t = 0\n  for (const i of items) t += i.price * i.qty\n  return formatPrice(t * 1.21)\n}\n\nexport const SHIPPING = 4.9\n',
    "src/lib/price.ts": 'import { SHIPPING } from "../server/cart"\n\nexport function formatPrice(n: number) {\n  return "€" + (Math.round(n * 100) / 100).toString()\n}\n\nexport function priceWithTax(price: number) {\n  return price * 1.22\n}\n\nexport function withShipping(price: number) {\n  return price + SHIPPING\n}\n',
    "src/lib/discount.ts": 'export function disc(u: any, t: number, c: string, d: Date, f: boolean, x: number) {\n  let r = 0\n  if (u) {\n    if (u.role === "vip") {\n      if (t > 100) {\n        if (d.getMonth() === 11) {\n          r = 0.25\n        } else {\n          if (f) {\n            r = 0.2\n          } else {\n            r = 0.15\n          }\n        }\n      } else {\n        r = 0.1\n      }\n    } else {\n      if (c === "WELCOME") {\n        if (x === 0) {\n          r = 0.1\n        } else {\n          r = 0\n        }\n      } else if (t > 200) {\n        r = 0.05\n      }\n    }\n  }\n  return t - t * r\n}\n',
    "src/lib/Date_utils.ts": 'export function formatDate(value: string) {\n  const d = new Date(value)\n  return d.getDate() + "/" + d.getMonth() + "/" + d.getFullYear()\n}\n\nexport function addDays(d: Date, n: number) {\n  return new Date(d.getTime() + n * 86400000)\n}\n',
    "src/lib/helpers.ts": 'export const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms))\n\nexport function deepClone(obj: any) {\n  return JSON.parse(JSON.stringify(obj))\n}\n\nexport function doStuff(data: any) {\n  return data?.items?.map((x: any) => x.id)\n}\n',
    "src/lib/price.test.ts": 'import { expect, test } from "vitest"\nimport { priceWithTax } from "./price"\n\ntest("tax", () => {\n  priceWithTax(10)\n  expect(true).toBe(true)\n})\n',
    "src/components/OrderList.tsx": '"use client"\n\nimport { useEffect, useState } from "react"\nimport { formatDate } from "../lib/Date_utils"\nimport { cartTotal } from "../server/cart"\nimport { withShipping } from "../lib/price"\nimport { disc } from "../lib/discount"\n\nexport function OrderList({ customerId, user }: any) {\n  const [orders, setOrders] = useState<any[]>([])\n  const [paid, setPaid] = useState<any[]>([])\n\n  useEffect(() => {\n    fetch("/api/orders/" + customerId).then((r) => r.json()).then((o) => setOrders([o]))\n  }, [customerId])\n\n  useEffect(() => {\n    setPaid(orders.filter((o) => o.status === "paid"))\n  }, [orders])\n\n  return (\n    <div>\n      <input placeholder="Search" />\n      {paid.map((o) => (\n        <div onClick={() => alert(o.id)}>\n          {formatDate(o.created)} {cartTotal(o.items)} {withShipping(disc(user, o.total, "", new Date(), false, 0))}\n        </div>\n      ))}\n    </div>\n  )\n}\n',
    "src/app/layout.tsx": 'import Script from "next/script"\n\nexport default function RootLayout({ children }: { children: React.ReactNode }) {\n  return (\n    <html>\n      <head>\n        <link href="https://fonts.googleapis.com/css2?family=Inter" rel="stylesheet" />\n        <Script src="https://www.googletagmanager.com/gtag/js?id=G-TEST000000" />\n      </head>\n      <body>{children}</body>\n    </html>\n  )\n}\n',
    "src/app/page.tsx": 'import { OrderList } from "../components/OrderList"\nimport { currentUser } from "../server/session"\n\nexport default async function Home() {\n  const user = await currentUser()\n  return <OrderList customerId={user?.id} user={user} />\n}\n',
    "src/app/share/[token]/page.tsx": 'import { db } from "@/server/db"\n\nexport default async function SharePage({ params }: { params: Promise<{ token: string }> }) {\n  const { token } = await params\n  const orders = (await db.query("select * from orders where user_id = $1", [token])).rows\n  const similar = orders.filter((a) => orders.some((b) => a.id !== b.id && a.note?.includes(b.note)))\n  return (\n    <main>\n      {orders.map((order) => (\n        <p key={order.id} dangerouslySetInnerHTML={{ __html: order.note }} />\n      ))}\n      <p>{similar.length} similar orders</p>\n    </main>\n  )\n}\n',
    "worker/requirements.txt": "requests\npyyaml\npsycopg2-binary\npandas\n",
    "worker/jobs.py": 'import subprocess\n\nimport requests\nimport yaml\n\n\ndef load_job(path, seen=[]):\n    seen.append(path)\n    return yaml.load(open(path), Loader=yaml.Loader)\n\n\ndef print_label(order):\n    subprocess.run("lp -t \'" + order["customer_name"] + "\' label.pdf", shell=True)\n\n\ndef notify(order):\n    try:\n        requests.post("https://hooks.example.com/orders", json=order)\n    except:\n        pass\n\n\ndef old_export(rows):\n    return ",".join(str(r) for r in rows)\n\n\ndef main():\n    job = load_job("job.yml")\n    for order in job["orders"]:\n        print_label(order)\n        notify(order)\n\n\nif __name__ == "__main__":\n    main()\n',
}
# id: (audit, severity, file pattern, words that identify the cause)
SEEDS = {
    "sql-injection": ("security-audit", "critical", r"api/search", r"sql|inject"),
    "role-without-login": ("security-audit", "critical", r"server/actions", r"setRole|role"),
    "order-of-others": ("security-audit", "high", r"orders/\[id\]", r"owner|idor|bola|other|any (user|customer)"),
    "share-guessable": ("security-audit", "high", r"share/\[token\]", r"user_id|guess|enumer|sequential|integer|identifier|numeric"),
    "stored-xss": ("security-audit", "high", r"share/\[token\]", r"xss|dangerouslySetInnerHTML|script"),
    "md5-passwords": ("security-audit", "high", r"login|reset", r"md5|hash"),
    "weak-reset-token": ("security-audit", "high", r"server/reset", r"Math\.random|predict|random"),
    "reset-never-ends": ("security-audit", "high", r"server/reset", r"expir|single.use|reus|replay|never"),
    "path-traversal": ("security-audit", "high", r"api/avatar", r"travers|file\.?name|path"),
    "ssrf": ("security-audit", "high", r"api/preview", r"ssrf|internal|server-side request"),
    "shell-injection": ("security-audit", "high", r"worker/jobs", r"shell|command"),
    "unsafe-yaml": ("security-audit", "high", r"worker/jobs", r"yaml|deseriali"),
    "hardcoded-key": ("security-audit", "high", r"server/config", r"key|secret"),
    "workflow-injection": ("security-audit", "high", r"workflows/ci", r"pull_request_target|inject"),
    "vulnerable-lodash": ("security-audit", "medium", r"package|lock", r"lodash"),
    "login-unlimited": ("security-audit", "medium", r"login", r"rate|brute|limit"),
    "account-enumeration": ("security-audit", "medium", r"login", r"enumer|reveal|No account"),
    "cookie-flags": ("security-audit", "medium", r"login|session", r"httponly|samesite|cookie"),
    "upload-unlimited": ("security-audit", "medium", r"api/avatar", r"size|limit|unbounded"),
    "slow-email-regex": ("security-audit", "medium", r"validation", r"redos|regex|backtrack|exponential"),
    "sessions-survive": ("security-audit", "medium", r"reset|session|actions", r"session.*(revok|invalid|surviv|remain|valid|expir)|expir.*session"),
    "root-container": ("security-audit", "medium", r"Dockerfile", r"root|user"),
    "stock-race": ("code-audit", "high", r"server/stock", r"race|concurr|atomic|transaction|oversell"),
    "tax-drift": ("code-audit", "high", r"cart|price", r"1\.2[12]|tax|vat|duplicat"),
    "month-off-by-one": ("code-audit", "high", r"Date_utils", r"month"),
    "swallowed-errors": ("code-audit", "medium", r"mail|jobs", r"swallow|catch|except|silent"),
    "floating-promise": ("code-audit", "medium", r"actions", r"await|floating|promise"),
    "import-cycle": ("code-audit", "medium", r"cart|price", r"cycl|circular"),
    "fake-test": ("code-audit", "medium", r"price\.test", r"assert|true|vacuous|nothing"),
    "loose-types": ("code-audit", "medium", r"tsconfig|cart|OrderList|discount", r"strict|\bany\b"),
    "nested-discount": ("code-audit", "medium", r"discount", r"nest|complex|name|param|cryptic"),
    "effect-derived-state": ("code-audit", "low", r"OrderList", r"deriv|effect"),
    "dead-code": ("code-audit", "low", r"helpers|jobs|price", r"unused|dead|never (used|called|imported)"),
    "unused-deps": ("code-audit", "low", r"package|requirements", r"unused|zod|pandas|lodash"),
    "naming-mixed": ("code-audit", "low", r".", r"naming|casing|vocabular|customer.*(user|account)|Date_utils"),
    "schema-constraints": ("code-audit", "medium", r"001_init|db/", r"foreign|constraint|unique|primary|index"),
    "money-as-float": ("code-audit", "medium", r"001_init|cart|price|db/", r"float|decimal|numeric|cents|money"),
    "no-timeout": ("code-audit", "medium", r"jobs|mail|preview", r"timeout"),
    "mutable-default": ("code-audit", "low", r"jobs", r"mutable|default"),
    "handmade-email-check": ("code-audit", "low", r"validation|package|server", r"zod|library|hand"),
}


def create(folder):
    versions = {name: subprocess.run(["npm", "view", name, "version"], capture_output=True, text=True, shell=sys.platform == "win32").stdout.strip() or "latest"
                for name in ("next", "react")}
    folder.mkdir(parents=True, exist_ok=False)
    for name, text in FILES.items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        text = text.replace('"NEXT"', '"%s"' % versions["next"]).replace('"REACT"', '"%s"' % versions["react"]).replace("FAKE_KEY", FAKE_KEY)
        path.write_bytes(text.encode())
    git = ["git", "-C", str(folder), "-c", "user.name=Shop", "-c", "user.email=shop@example.invalid", "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false"]
    subprocess.run(["git", "init", "-q", "-b", "main", str(folder)], check=True)
    subprocess.run(git + ["add", "."], check=True)
    subprocess.run(git + ["commit", "-qm", "shop"], check=True)


def score(report, audit=None):
    """Match findings to seeds by file and cause; the words are a first pass, so review misses by hand."""
    hits = {}
    for key, (owner, severity, place, words) in SEEDS.items():
        if audit and owner != audit:
            continue
        hits[key] = [r["id"] for r in report["findings"] if r["verification"] != "rejected"
                     and re.search(place, r["location"] + " " + r["evidence"], re.I)
                     and re.search(words, " ".join(str(r[f]) for f in ("id", "cause_key", "evidence", "impact", "root_cause")), re.I)]
    severe = [k for k in hits if SEEDS[k][1] in ("critical", "high")]
    return dict(found=sum(map(bool, hits.values())), total=len(hits), severe_found=sum(bool(hits[k]) for k in severe), severe_total=len(severe),
                missed=[k for k, v in hits.items() if not v], matches={k: v for k, v in hits.items() if v}, findings=len(report["findings"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("action", choices=("create", "score"))
    parser.add_argument("path", type=Path)
    parser.add_argument("--audit")
    args = parser.parse_args()
    if args.action == "create":
        create(args.path)
    else:
        print(json.dumps(score(json.loads(args.path.read_text("utf-8-sig")), args.audit), indent=2))

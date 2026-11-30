"""Expansion data for cheatsheet-pages batch 9: typescript.

Same contract as batches 2-8: every code line below was transcribed verbatim
from typescript-cheatsheet/CHEATSHEET.md and is re-verified against the
source by generate.py's verify_against_sources() on every build.
"""

REPOS9 = {
    "typescript": {
        "name": "TypeScript Cheatsheet",
        "repo_url": "https://github.com/Ezra-Zhao/typescript-cheatsheet",
        "source": "typescript-cheatsheet/CHEATSHEET.md",
        "card": "typescript-cheatsheet.png",
        "card_alt": "TypeScript Cheatsheet one-page card — 30 compile-verified entries",
        "global_note": (
            "Every snippet on these pages was compiled with tsc --strict "
            "(TypeScript 5.9.3, Node 24), every type claimed in the prose "
            "was proven with a type-identity assertion, and every quoted "
            "error (TS2322, TS2345, TS2353, …) was reproduced from a "
            "minimal file first. Types are compile-time only: they are "
            "erased from the emitted JavaScript, which is why the "
            "trust-boundary pages validate unknown data at runtime "
            "instead of casting it."
        ),
    },
}

PAGES9 = [
    {"repo": "typescript", "slug": "annotations-and-inference",
     "title": "When to annotate types in TypeScript — and when inference already knows",
     "scenario": "You are annotating every variable by hand, and the annotations keep drifting out of sync with the code.",
     "code": """function greet(name: string): string {
  return `Hello, ${name}`;
}
const count = 42;               // number
const names = ["ada", "grace"]; // string[]
const total = greet("ada").length + count; // number""",
     "note": "Annotate what the compiler cannot see: parameters, and values that arrive from outside (JSON, env, user input). Everything local is inferred exactly — total above is number and is checked like it. Over-annotating is not safer; it is just more text to keep in sync."},
    {"repo": "typescript", "slug": "arrays-tuples-readonly",
     "title": "Arrays, tuples and readonly arrays in TypeScript — number[] vs [number, number]",
     "scenario": "You need a value that is not just a list, but a fixed shape: exactly two numbers, in this order — or a list nothing may mutate.",
     "code": """const scores: number[] = [90, 85, 100];
const point: [number, number] = [3, 4];
const entry: [string, number, boolean] = ["age", 36, true];
const primes: readonly number[] = [2, 3, 5];
// primes.push(7); // ✗ TS2339: Property 'push' does not exist on type 'readonly number[]'""",
     "note": "An array type says any length, one element type; a tuple says this length, these types, in this order — the right shape for coordinates, CSV rows and multi-value returns. readonly removes the mutating methods from the type, so push is not discouraged, it is absent (TS2339, reproduced)."},
    {"repo": "typescript", "slug": "object-types-optional-readonly",
     "title": "Optional and readonly properties in TypeScript object types — ? and readonly",
     "scenario": "A property is sometimes absent, and another must never change after creation — and you want the compiler, not a comment, to enforce both.",
     "code": """interface User {
  id: number;
  name: string;
  email?: string;           // optional: absent is a legal state
  readonly createdAt: Date; // set once, at creation
}
const u: User = { id: 1, name: "Ada", createdAt: new Date() };
const mail = u.email; // string | undefined — check before use
// u.createdAt = new Date(); // ✗ TS2540: Cannot assign to 'createdAt' because it is a read-only property""",
     "note": "? makes absence a legal, visible state: reading the property yields string | undefined, so the compiler makes you handle the missing case. readonly is enforced on assignment (TS2540). And a fresh object literal is checked for properties the type does not know (TS2353) — a typo'd key in a literal is an error, not a silent extra."},
    {"repo": "typescript", "slug": "interface-vs-type-alias",
     "title": "interface vs type in TypeScript — which one should you use?",
     "scenario": "Both keywords seem to describe object shapes, and you need the working rule for picking one.",
     "code": """interface Point { x: number }
interface Point { y: number } // declaration merging: Point now has x AND y
const p: Point = { x: 1, y: 2 };
type Id = string | number;
type Pair<T> = [T, T];
type Keys = keyof Point; // "x" | "y\"""",
     "note": "The working rule: interface for object shapes you might extend, merge or implement; type for everything else — unions, tuples, mapped and conditional results. Declaration merging (two interface Point blocks becoming one) is real and occasionally useful for augmenting library types; it is also why two same-named interfaces never conflict-error the way duplicate types do."},
    {"repo": "typescript", "slug": "union-and-intersection",
     "title": "Union vs intersection types in TypeScript — A | B vs A & B",
     "scenario": "You need a value that is exactly one of a set of states — or an object that carries every field of two shapes at once.",
     "code": """type Status = "pending" | "paid" | "shipped"; // union: exactly one of these
let s: Status = "paid";
type Named = { name: string };
type Aged = { age: number };
type Person = Named & Aged; // intersection: all of these, at once
const person: Person = { name: "Ada", age: 36 };""",
     "note": "A union A | B is a value that is one of the members — you may only use what all members share until you narrow it. An intersection A & B is a value that is every member at once — object types compose with it, which is how mixins and cross-cutting fields (& { id: string }) are built."},
    {"repo": "typescript", "slug": "literal-types-and-as-const",
     "title": "Literal types and as const in TypeScript — from values to types",
     "scenario": "You have a list of allowed values in code and the same list again as a type, and the two keep drifting apart.",
     "code": """let changing = "north"; // string — widened, because a let can change
const fixed = "north";  // "north" — a literal type, because a const cannot
const dirs = ["north", "south"] as const;
type Dir = (typeof dirs)[number]; // "north" | "south"
const config = { mode: "prod", retries: 3 } as const;""",
     "note": "A let widens \"north\" to string because the binding can be reassigned; a const keeps the literal. as const applies that recursively to a whole literal — arrays become readonly tuples, object properties become readonly literals — and (typeof dirs)[number] then extracts the element union. One source of truth for a value list and its type."},
    {"repo": "typescript", "slug": "enums-vs-const-objects",
     "title": "Enums vs const objects in TypeScript — and the numeric-enum trap",
     "scenario": "You are choosing between a real enum and a plain const object with a union of its values — and want to know what each one really costs.",
     "code": """enum Color { Red, Green, Blue } // a real runtime object; values are 0, 1, 2
const c: Color = Color.Green;   // 1
const label = Color[1];         // "Green" — numeric enums map backwards too
const STATUS = { Open: "open", Closed: "closed" } as const;
type Status = (typeof STATUS)[keyof typeof STATUS]; // "open" | "closed\"""",
     "note": "An enum gives you a namespace, a runtime object to iterate, and (for numeric enums) a reverse mapping — at the price of emitted JavaScript and one asymmetry, verified in both directions: a bare literal that is not a member is refused (const bad: Color = 99 fails with TS2322), but any value merely typed number walks straight in — the checker trusts the number type, never the value. The const-object union emits nothing and its values are the plain strings that end up in your JSON anyway."},
    {"repo": "typescript", "slug": "narrowing-and-discriminated-unions",
     "title": "How to narrow union types in TypeScript — typeof, in, instanceof, discriminated unions",
     "scenario": "A value is string | number, or one of several object shapes, and you need the compiler to know which one you are holding inside each branch.",
     "code": """function formatId(id: string | number): string {
  if (typeof id === "string") return id.toUpperCase(); // string in here
  return id.toFixed(0);                                // number in here
}
function speak(pet: Cat | Dog): string {
  if ("meow" in pet) return "cat"; // `in` narrows by property presence
  return "dog";
}
type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; w: number; h: number };
function area(s: Shape): number {
  switch (s.kind) {
    case "circle": return Math.PI * s.radius ** 2; // s is the circle variant here
    case "rect":   return s.w * s.h;               // and the rect variant here
  }
}""",
     "note": "The compiler tracks control flow: inside each branch the union is reduced to the member the check proves. typeof covers primitives, instanceof covers classes, and in covers has-this-property — the one that works on plain object shapes. When every variant carries the same literal-typed tag (kind), checking the tag narrows the whole object — no casts, no optional fields that are present only sometimes."},
    {"repo": "typescript", "slug": "type-predicates-and-assertion-functions",
     "title": "Type predicates and assertion functions in TypeScript — x is string, asserts x is T",
     "scenario": "Your own validation function knows more than the compiler does, and you want that knowledge to narrow types for the code after the call.",
     "code": """function isString(x: unknown): x is string {
  return typeof x === "string";
}
function assertDefined<T>(x: T | undefined, label: string): asserts x is T {
  if (x === undefined) throw new Error(`${label} is undefined`);
}""",
     "note": "A predicate (x is string) makes your own function a narrowing check the compiler believes — the contract is on you: if the function lies, every narrowed use downstream is a lie too. An assertion function goes further: code after the call is typed as if the check passed, because the function throws when it has not."},
    {"repo": "typescript", "slug": "exhaustive-checks-with-never",
     "title": "Exhaustive switch checks in TypeScript — make never stand guard",
     "scenario": "Someone will add a new member to your union next month, and you want the build — not a user — to find every switch that forgot to handle it.",
     "code": """type Light = "red" | "yellow" | "green";
function action(l: Light): string {
  switch (l) {
    case "red":    return "stop";
    case "yellow": return "slow";
    case "green":  return "go";
    default:
      const _exhaustive: never = l; // a missing case makes THIS line the error
      return _exhaustive;
  }
}""",
     "note": "In the default branch l has been narrowed to whatever the cases missed — with full coverage, that is never, and the assignment compiles. Verified the other direction: add \"blue\" to the union without a case, and this exact line fails with TS2322 because \"blue\" is not assignable to never. The union itself becomes the checklist."},
    {"repo": "typescript", "slug": "generics-constraints-and-defaults",
     "title": "Generics in TypeScript — inference, constraints, and the literal-widening surprise",
     "scenario": "You want one function that works for many types without giving up checking — and to know exactly what type it returns for literal arguments.",
     "code": """function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
const n = first([1, 2, 3]);   // number | undefined
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}
const w = longest("ada", "grace"); // "ada" | "grace" — NOT string: T is inferred""",
     "note": "T is inferred from the arguments and flows to the return type — first on numbers returns number | undefined, not any (empty arrays are real, and the honest signature says so). A constraint (T extends { length: number }) is the price of using a property on a generic value. And one inference fact proven by assertion: longest(\"ada\", \"grace\") returns the literal union \"ada\" | \"grace\", not string — literals that infer a type parameter keep their literal types, so widen explicitly when the wider type is what you mean."},
    {"repo": "typescript", "slug": "keyof-typeof-indexed-access",
     "title": "keyof, typeof and indexed access types in TypeScript — derive types, don't restate them",
     "scenario": "A shape is defined once, and you need its keys, one field's type, or an accessor whose return type follows the key — without copying the shape by hand.",
     "code": """const defaults = { host: "localhost", port: 8080, debug: false };
type Defaults = typeof defaults;  // a value's type, lifted into type land
type DefaultKey = keyof Defaults; // "host" | "port" | "debug"
function get<K extends keyof Defaults>(key: K): Defaults[K] {
  return defaults[key];
}
const port = get("port"); // number — not string | number | boolean
type User = ApiResponse["user"];         // { id: number; name: string; tags: string[] }
type Tags = ApiResponse["user"]["tags"]; // string[]""",
     "note": "typeof (in type position) reads a value's type; keyof turns an object type into the union of its keys; T[K] looks a property type up instead of restating it. Together they build accessors whose return type follows the key — get(\"port\") is number because K is pinned to \"port\" — and derived types that track their source: retype tags in ApiResponse and Tags follows."},
    {"repo": "typescript", "slug": "mapped-types",
     "title": "Mapped types in TypeScript — rebuild a shape key by key",
     "scenario": "You need a variant of an existing shape — every field nullable, or readonly stripped — computed from the original, not retyped.",
     "code": """interface Account { id: number; balance: number }
type Nullable<T> = { [K in keyof T]: T[K] | null };
type MaybeAccount = Nullable<Account>; // { id: number | null; balance: number | null }
type Mutable<T> = { -readonly [K in keyof T]: T[K] };""",
     "note": "{ [K in keyof T]: ... } iterates the keys and computes each property's new type from the old one. The - modifiers remove readonly/? instead of adding them. Partial, Readonly and friends in the utility-types page are exactly this, shipped in the standard library."},
    {"repo": "typescript", "slug": "conditional-types-and-infer",
     "title": "Conditional types and infer in TypeScript — if/else for types",
     "scenario": "A type needs to branch: if the input is an array, give me its element type; otherwise give me the input back.",
     "code": """type ElementOf<T> = T extends readonly (infer U)[] ? U : T;
type A = ElementOf<string[]>; // string
type B = ElementOf<number>;   // number — not an array, so it falls through
type IsString<T> = T extends string ? "yes" : "no";
type C = IsString<"hi">; // "yes"
type D = IsString<42>;   // "no\"""",
     "note": "T extends X ? A : B branches on assignability. infer U declares a placeholder the compiler fills by pattern-matching — here, the element type, whatever it is. All four results were proven with type-identity assertions, not eyeballed: ElementOf<string[]> is string, and a non-array falls through unchanged."},
    {"repo": "typescript", "slug": "template-literal-types",
     "title": "Template literal types in TypeScript — string patterns as types",
     "scenario": "Valid values are strings with a shape — /users/42 yes, /users/abc no — and you want the compiler to enforce the pattern.",
     "code": """type Route = `/users/${number}` | `/posts/${number}`;
const r: Route = "/users/42"; // ok
// const bad: Route = "/users/abc"; // ✗ TS2322: Type '"/users/abc"' is not assignable to type 'Route'
type Verb = "get" | "post";
type HandlerName = `on${Capitalize<Verb>}`; // "onGet" | "onPost\"""",
     "note": "A template literal type is a pattern strings must match, with holes filled by other types — including unions, which distribute: on${Capitalize<Verb>} produces one literal per verb. The failure above is real (TS2322, reproduced): \"/users/abc\" matches no pattern, because abc is not a number."},
    {"repo": "typescript", "slug": "satisfies-operator",
     "title": "The satisfies operator in TypeScript — check the shape, keep the literals",
     "scenario": "You want a value validated against a wide type, but annotating it with that type widens the properties and breaks the precise uses below.",
     "code": """const palette = {
  red: [255, 0, 0],
  green: "#00ff00",
} satisfies Record<string, string | number[]>;
const channel = palette.red[0];          // number
const hex = palette.green.toUpperCase(); // string method, available""",
     "note": "An annotation replaces the inferred type with the wider one; satisfies only validates against it and keeps the precise inferred type — palette.red stays number[] and palette.green stays string. That is the whole difference, and it is the difference between palette.green.toUpperCase() compiling and not. (Annotating : Record<string, string | number[]> instead would widen both properties — and the toUpperCase call would fail.)"},
    {"repo": "typescript", "slug": "utility-types",
     "title": "TypeScript utility types — Partial, Pick, Omit, Record, ReturnType, Awaited",
     "scenario": "You need a partial version of a shape for updates, a view with two fields dropped, or a wrapper typed entirely from the function it wraps.",
     "code": """interface Todo { id: number; title: string; done: boolean }
type TodoPatch = Partial<Todo>;            // every property optional — for updates
type TodoFull = Required<TodoPatch>;       // every property required again
type TodoView = Pick<Todo, "id" | "title">; // keep only these
type TodoNoId = Omit<Todo, "id">;           // drop only these
type FrozenTodo = Readonly<Todo>;          // every property readonly
const byId: Record<number, Todo> = {};     // keys of one type, values of another
type FetchResult = Awaited<ReturnType<typeof fetchUser>>; // { name: string }
type FetchArgs = Parameters<typeof fetchUser>;            // [id: number]""",
     "note": "The everyday six reshape objects: Partial/Required flip optionality, Readonly flips mutability, Pick/Omit select keys by name, Record builds a dictionary type. ReturnType extracts what a function returns, Parameters its argument tuple, and Awaited unwraps a promise (recursively) — chained, they let a wrapper be typed entirely from the function it wraps, which is the standard trick behind typed API clients. Each result was proven by type-identity assertion."},
    {"repo": "typescript", "slug": "unknown-any-never",
     "title": "unknown vs any vs never in TypeScript — and why as checks nothing",
     "scenario": "Three types all look like 'nothing much', and picking the wrong one either disables the checker or silences it with a lie.",
     "code": """let anything: any = JSON.parse("{}");
anything.noCheck.atAll(); // any: the compiler looks away — runtime's problem
let mystery: unknown = JSON.parse("{}");
// mystery.foo; // ✗ TS18046: 'mystery' is of type 'unknown'
function fail(msg: string): never { throw new Error(msg); } // never returns
const raw: unknown = "42";
const viaUnknown = raw as unknown as number; // compiles — and is a lie at runtime""",
     "note": "any opts out of checking entirely and infects everything it touches. unknown is the honest top type: anything may be assigned to it, and nothing may be done with it until a check narrows it (TS18046 enforces the pause). never is the empty type — the return of functions that cannot return. And as performs no runtime conversion: viaUnknown is typed number and holds the string \"42\" when run, proven at runtime. Use assertions at validated boundaries; everywhere else, narrow."},
    {"repo": "typescript", "slug": "branded-types",
     "title": "Branded types in TypeScript — stop swapping same-shaped IDs",
     "scenario": "User IDs and order IDs are both strings, so the compiler happily lets you pass one where the other belongs — until you brand them.",
     "code": """type UserId = string & { readonly __brand: "UserId" };
type OrderId = string & { readonly __brand: "OrderId" };
function loadUser(id: UserId): string { return `user ${id}`; }
// loadUser("u-1"); // ✗ TS2345: a plain string is not a UserId — that is the point""",
     "note": "Intersecting with a phantom brand property makes two string types incompatible with zero runtime cost — the brand exists only in the checker. Passing a raw string, or an OrderId, to loadUser fails (TS2345, reproduced); the only way in is a validating constructor that checks the raw value first, which is where the one earned cast belongs."},
    {"repo": "typescript", "slug": "guard-the-payload",
     "title": "How to validate unknown JSON payloads in TypeScript — guard, don't cast",
     "scenario": "Data arrived from JSON.parse — which returns any — and unvalidated data is about to leak into your typed code.",
     "code": """interface Payload { userId: number; title: string }
function isPayload(x: unknown): x is Payload {
  if (typeof x !== "object" || x === null) return false;
  const o = x as Record<string, unknown>;
  return typeof o.userId === "number" && typeof o.title === "string";
}
const raw: unknown = JSON.parse('{"userId":7,"title":"hi"}');""",
     "note": "The discipline: name it unknown at the boundary, check every field you rely on inside a predicate, and let the narrowed type be earned by the checks. The one cast inside (as Record<...>) only widens to some object so the fields can be inspected; each field is still verified before the predicate says yes. This is how unvalidated data — including code an AI wrote for you — stays out of typed code."},
    {"repo": "typescript", "slug": "classes-parameter-properties-implements",
     "title": "TypeScript classes — private, parameter properties, implements",
     "scenario": "You want a class checked against an interface, fields declared without boilerplate, and internals the compiler keeps private.",
     "code": """interface Repository { save(data: string): void }
class MemoryRepo implements Repository {
  private items: string[] = [];                 // visible only inside this class
  constructor(private readonly name: string) {} // parameter property: declares + assigns
  save(data: string): void { this.items.push(data); }
  get size(): number { return this.items.length; }
}""",
     "note": "implements checks the class against the interface at compile time. A constructor parameter with a modifier is a parameter property — declaration and assignment in one stroke. And private is a compile-time boundary: reaching for repo.items from outside is TS2341 (reproduced). It is not a runtime lock — the field exists in the emitted JS — so treat it as architecture, not security."},
    {"repo": "typescript", "slug": "modules-and-declaration-files",
     "title": "import type and .d.ts declaration files — types for code you don't control",
     "scenario": "Some imports are types only and must never reach the emitted JavaScript — and some code exists only as JavaScript or a host global, yet you want your calls to it checked.",
     "code": """import type { Point } from "./types"; // types only — erased from the emitted JS
import { ORIGIN } from "./types";    // a real value import
declare const APP_VERSION: string;
declare function trackEvent(name: string, props?: Record<string, unknown>): void;
const v: string = APP_VERSION; // checked against the declaration""",
     "note": "import type states nothing here exists at runtime, so the import is guaranteed erased — the safe form under verbatimModuleSyntax, where a plain import of a type can survive into the JS and fail. A .d.ts file is a contract with no implementation: declarations carry types and signatures, never implementations, and let the checker verify your calls against a plain-JS library or host global. A wrong declaration is worse than none, because the compiler will believe it."},
    {"repo": "typescript", "slug": "tsconfig-strict-flags",
     "title": "tsconfig strict flags that change everyday code — strictNullChecks, noUncheckedIndexedAccess",
     "scenario": "Two flags decide whether null sneaks into a string and whether an index read admits it might miss — and only one of them is in strict.",
     "code": """//   let s: string = null;
//     ✗ TS2322: Type 'null' is not assignable to type 'string'
//   return xs[i];  // where string is promised
//     ✗ TS2322: Type 'string | undefined' is not assignable to type 'string'
function middle(xs: string[]): string | undefined {
  return xs[Math.floor(xs.length / 2)]; // indexing may miss — the type admits it
}""",
     "note": "Both refusals were reproduced under the flags — and the same code compiles with them off, which is the point: strictNullChecks makes null/undefined real types that must be declared to be allowed, and noUncheckedIndexedAccess makes every index read T | undefined, because arrays do have holes and indices do miss. \"strict\": true turns on the first (and eight siblings); the second is separate and worth adding."},
    {"repo": "typescript", "slug": "async-promise-typing",
     "title": "Async functions and Promise typing in TypeScript — what await really returns",
     "scenario": "An async function returns plain values in its body, yet callers receive promises — you want the types to say exactly that, at every step.",
     "code": """interface User { id: number; name: string }
async function fetchUser(id: number): Promise<User> {
  return { id, name: "Ada" }; // the plain return value is wrapped in a Promise
}
async function main(): Promise<string> {
  const user = await fetchUser(1); // await unwraps: user is User, not Promise<User>
  const [a, b] = await Promise.all([fetchUser(1), fetchUser(2)]); // both User
  return `${user.name}/${a.id}/${b.id}`;
}""",
     "note": "An async function's declared return is always a Promise<T> even though you return a plain T — the wrapping is the function's job. await unwraps exactly one layer, and Promise.all preserves the tuple of unwrapped types. Verified at runtime as well as by the checker: this main() resolves to \"Ada/1/2\" when run."},
    {"repo": "typescript", "slug": "reading-a-tsc-error",
     "title": "How to read a TypeScript compiler error — decode it right to left",
     "scenario": "tsc prints a long assignability error and you are reading it left to right, starting from your code instead of from what was required.",
     "code": """function double(n: number): number { return n * 2; }
const ok = double(21);
// double("21");
// ✗ error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.""",
     "note": "Nearly every tsc error is an assignability story: something of one type was offered where another was required. The message names the source first and the target last, which is why reading right-to-left — what was required, what did I hand it — finds the culprit faster. The code after TS names the error class: 2345 is always an assignability failure at a call site. The quoted error is the compiler's actual output for the commented call, reproduced verbatim."},
]

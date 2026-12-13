// The UI-only preference may lose Secure ONLY for explicitly opted-in HTTP.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const appRoot = path.resolve(__dirname, "..");
const sourcePath = path.resolve(appRoot, process.argv[2]);
if (sourcePath !== appRoot && !sourcePath.startsWith(appRoot + path.sep)) {
  throw new Error("Preference source must stay inside the app");
}
const source = fs.readFileSync(sourcePath, "utf8");
for (const [scheme, flag, expected] of [
  ["http", undefined, true],
  ["http", "0", true],
  ["http", "true", true],
  ["http", "1", false],
  ["https", "1", true],
  ["https", "0", true],
]) {
  const url = new URL(`${scheme}://ha.example.test/api/hassio_ingress/test/`);
  class Element {
    setAttribute(name, value) {
      this[name] = value;
    }
  }
  class XHR {
    open(method, target) {
      this.request = [method, target];
    }
  }
  const elementStub = () =>
    class {
      setAttribute(name, value) {
        this[name] = value;
      }
    };
  const window = {
    location: url,
    history: { pushState() {}, replaceState() {} },
    fetch() {},
    WebSocket: class {
      close() {
        this.closed = true;
      }
    },
  };
  const context = vm.createContext({
    window,
    URL,
    Request,
    XMLHttpRequest: XHR,
    Element,
    HTMLScriptElement: elementStub(),
    HTMLLinkElement: elementStub(),
    HTMLImageElement: elementStub(),
    HTMLIFrameElement: elementStub(),
    HTMLAnchorElement: elementStub(),
    HTMLSourceElement: elementStub(),
    HTMLFormElement: elementStub(),
    document: {
      baseURI: url.href,
      currentScript: {
        src: `${url.origin}/api/hassio_ingress/test/__unifi_ingress_adapter.js`,
        dataset: { httpCompat: flag },
      },
    },
  });
  vm.runInContext(source, context);
  assert.equal(window.__unifiIngress.cookieSecure, expected);
  assert.equal(Object.isFrozen(window.__unifiIngress), true);
}
console.log("Ingress preference HTTP opt-in/HTTPS defaults verified.");

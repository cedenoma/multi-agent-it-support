
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const source = fs.readFileSync(
    "static/script.js",
    "utf8"
);

// Minimal browser environment for link validation
const context = vm.createContext({
    URL,
    document: {
        getElementById: () => ({
            addEventListener: () => {}
        })
    }
});

vm.runInContext(source, context);

const tests = [
    ["Official Epson website",
        "https://epson.com/Support", true],

    ["Official Microsoft subdomain",
        "https://support.microsoft.com", true],

    ["Official HP website",
        "https://support.hp.com", true],

    ["Fake manufacturer domain",
        "https://epson.com.fake-site.com", false],

    ["Unknown download website",
        "https://unknown-download.com", false],

    ["Insecure HTTP link",
        "http://epson.com", false],

    ["JavaScript URL",
        "javascript:alert(1)", false],

    ["Data URL",
        "data:text/html,test", false],

    ["Misleading credentials",
        "https://epson.com@fake-site.com", false],

    ["Nonstandard port",
        "https://epson.com:8080", false],

    ["Invalid URL",
        "not-a-url", false],

    ["Lookalike domain",
        "https://fake-epson.com", false]
];

console.log("=== LINK SECURITY TESTS ===");

for (const [name, url, expected] of tests) {
    assert.equal(
        context.isSafeLink(url),
        expected,
        name
    );

    console.log(`${name} - PASSED`);
}

console.log(
    `\nALL ${tests.length} LINK TESTS PASSED`
);

// Minimal DOM environment for rendering tests
context.document.createTextNode = text => ({
    tag: "#text",
    textContent: text
});

context.document.createElement = tag => ({
    tag: tag,
    textContent: ""
});

function render(message) {
    const container = {
        children: [],
        appendChild(node) {
            this.children.push(node);
        }
    };

    context.renderFormattedMessage(
        container,
        message
    );

    return container.children;
}

console.log("\n=== MARKDOWN RENDERING TESTS ===");

// Test 1: Bold formatting
const bold = render("**Epson Support**");

assert.ok(
    bold.some(node =>
        node.tag === "strong" &&
        node.textContent === "Epson Support"
    )
);

console.log("Bold formatting - PASSED");

// Test 2: Trusted clickable link
const trusted = render(
    "[Epson Support](https://epson.com/Support)"
);

const link = trusted.find(
    node => node.tag === "a"
);

assert.ok(link);
assert.equal(link.href, "https://epson.com/Support");
assert.equal(link.target, "_blank");
assert.equal(link.rel, "noopener noreferrer");

console.log("Trusted clickable link - PASSED");

// Test 3: Block untrusted links
const blocked = render(
    "[Download](https://unknown-download.com)"
);

assert.ok(
    !blocked.some(node => node.tag === "a")
);

assert.ok(
    blocked.some(node =>
        node.textContent.includes("[Link blocked]")
    )
);

console.log("Untrusted link blocking - PASSED");

// Test 4: Raw HTML remains plain text
const rawHtml = render(
    "<script>alert(1)</script>"
);

assert.ok(
    rawHtml.every(node => node.tag === "#text")
);

console.log("Raw HTML protection - PASSED");

console.log("\nALL 4 RENDERING TESTS PASSED");
console.log("ALL 16 JAVASCRIPT TESTS PASSED");

import assert from "node:assert/strict";
import { describe, it } from "node:test";

import { cleClient, prefixeClient } from "../client.ts";
import { Limiteur } from "./limite.ts";

describe("Limiteur", () => {
  it("refuse au-delà du plafond puis rouvre après la fenêtre", () => {
    const l = new Limiteur(2, 1000);
    assert.ok(l.verifier("a", 0).autorise);
    assert.ok(l.verifier("a", 100).autorise);
    const refus = l.verifier("a", 200);
    assert.equal(refus.autorise, false);
    if (!refus.autorise) assert.equal(refus.reessayerDansS, 1);
    assert.ok(l.verifier("b", 200).autorise);
    assert.ok(l.verifier("a", 1001).autorise);
  });
});

const CLOUDFLARE = "104.16.0.1";

describe("cleClient", () => {
  it("un préfixe falsifié ne crée pas un second compteur", () => {
    const l = new Limiteur(1, 60_000);
    const premier = cleClient(
      new Headers({ "x-forwarded-for": `1.1.1.1, 203.0.113.50, ${CLOUDFLARE}` }),
    );
    const second = cleClient(
      new Headers({ "x-forwarded-for": `8.8.8.8, 203.0.113.50, ${CLOUDFLARE}` }),
    );
    assert.equal(premier, "203.0.113.50");
    assert.equal(second, "203.0.113.50");
    assert.equal(l.verifier(premier, 0).autorise, true);
    const refus = l.verifier(second, 1);
    assert.equal(refus.autorise, false);
  });

  it("avec la chaîne client puis Cloudflare, la clé est l'IP du client", () => {
    assert.equal(
      cleClient(new Headers({ "x-forwarded-for": `203.0.113.10, ${CLOUDFLARE}` })),
      "203.0.113.10",
    );
    assert.equal(
      cleClient(new Headers({ "x-forwarded-for": "203.0.113.10, 104.23.255.255" })),
      "203.0.113.10",
    );
    assert.equal(
      cleClient(new Headers({ "x-forwarded-for": "203.0.113.10, 104.15.255.255" })),
      "104.15.255.255",
    );
    assert.equal(cleClient(new Headers({ "x-forwarded-for": "2606:4700::1" })), "inconnu");
    assert.equal(
      cleClient(new Headers({ "x-forwarded-for": "203.0.113.10, 2a06:98c8::1" })),
      "2a06:98c8:0:0::/64",
    );
  });

  it("retombe sur X-Real-IP si l'en-tête manque ou si chaque hop est Cloudflare", () => {
    assert.equal(cleClient(new Headers()), "inconnu");
    assert.equal(
      cleClient(new Headers({ "x-real-ip": "198.51.100.7" })),
      "198.51.100.7",
    );
    assert.equal(
      cleClient(
        new Headers({
          "x-forwarded-for": "104.16.0.1, 172.64.0.1",
          "x-real-ip": "198.51.100.7",
        }),
      ),
      "198.51.100.7",
    );
    assert.equal(cleClient(new Headers({ "x-forwarded-for": "104.16.0.1" })), "inconnu");
  });
});

describe("prefixeClient", () => {
  it("regroupe une IPv6 par /64, sous toutes ses écritures", () => {
    const cle = prefixeClient("2001:db8:0:1::1");
    assert.equal(cle, "2001:db8:0:1::/64");
    assert.equal(prefixeClient("2001:0db8:0000:0001:ffff:ffff:ffff:ffff"), cle);
    assert.equal(cleClient(new Headers({ "x-forwarded-for": "2001:db8:0:1::2" })), cle);
    assert.notEqual(prefixeClient("2001:db8:0:2::1"), cle);
  });

  it("laisse IPv4 telle quelle et déballe l'IPv4 dans IPv6", () => {
    assert.equal(prefixeClient("203.0.113.5"), "203.0.113.5");
    assert.equal(prefixeClient("::ffff:203.0.113.5"), "203.0.113.5");
    assert.equal(prefixeClient("::1"), "0:0:0:0::/64");
  });
});

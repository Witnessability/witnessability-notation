# Witnessability Notation 0.10

A clerk has a receipt for noticeboard request NB-42. What would let the clerk conclude that the office issued a decision? Witnessability Notation draws the boundary that produced the receipt, the claims it supports, and the point at which the receipt runs out as evidence.

**Version 0.10 is an informative draft.** The current diagram source format is `wn: "0.7"`. The version of the reference generator used to check this edition is 0.10.1. The repository provides versioned machine-readable assets and a pair of worked inputs. The reading edition and illustrated offline kit are available through the [fixed 0.10 overview](https://witnessability.io/notation/0.10/). For the edition currently recommended on the site, use the [Notation overview](https://witnessability.io/notation/).

![An intake receipt supports receipt of NB-42. Issuance of a decision remains open.](examples/submission-received.svg)

## Try a diagram

Open the [worked example](examples/README.md). In one file the service controls the boundary that issued the receipt. The second file adds an empty control band. Both checks reject the empty band. JSON Schema reports the length of the empty array. The reference generator identifies the corresponding rule, WF-32.

With Python 3.9 or later, verify all files listed in the [release record](RELEASE.json) against their published SHA-256 values:

```sh
python3 tools/verify_release.py
```

With the Python package `jsonschema` 4.18 or later installed, run the structural checks on both examples as well:

```sh
python3 tools/verify_release.py --schema
```

The example notes identify separately what the reference generator checked. The public verification script checks the inventory and optionally runs JSON Schema. The reference generator is available on request.

## Files for implementations

| File | Use |
|---|---|
| [Current source schema](schemas/source.schema.json) | Validate structural fields and the supported diagram source versions. |
| [Archived 0.5 schema](schemas/source-0.5.schema.json) | Reproduce checks against the schema previously distributed with 0.5. |
| [RDF vocabulary](vocabulary/wn.ttl) | Resolve the terms used to describe a claim situation, including verdicts and record order. |
| [JSON-LD context](vocabulary/context.jsonld) | Expand the compact JSON-LD terms using the same namespace. |
| [Edition notes](CHANGES.md) | Read the scope of 0.10 and the correction to the conformance clause. |

The namespace is `https://witnessability.io/ns/wn#`. The [online vocabulary index](https://witnessability.io/ns/wn/) lists its terms. The [release record](RELEASE.json) gives the canonical site address of each machine-readable file and the digest of the original offline kit. A personalized download from the Reader includes a manifest for its delivered bytes.

The grants for text, machine-readable materials and example source files are identified individually in the [licence notice](NOTICE.md).

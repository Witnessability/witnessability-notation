# Submission received / decision issued

A fictional applicant submits a noticeboard request called NB-42. The applicant’s records clerk has one document, a receipt from the intake register. Both claims are in scope. The clerk assesses what that receipt supports.

| Claim | Finding from the receipt | Grounds |
| --- | --- | --- |
| The office received NB-42. | Supported | The clerk accepts the office’s identity and the register description. The receipt names NB-42, and the register issues it only after accepting the submission. |
| A decision was issued on NB-42. | Unsupported | The intake receipt contains no decision. The clerk has no record from the separate decision process. Whether anyone issued a decision remains open. |

These are the premises of the example. In a real case the clerk would need grounds for attributing the receipt, linking it to the submission and relying on the register’s stated behaviour. A checker can read the findings and validate the diagram’s form. The example supplies no real receipt or decision.

[Open the rendered SVG](submission-received.svg). Its embedded description gives the findings and premises in reading order. The v0.7 label in the generated image identifies the diagram source format. This example accompanies edition 0.10.

## Reproduce the checks

The two JSON files use Witnessability Notation source format 0.7. The following commands were run with reference generator 0.10.1 and its matching source schema.

```sh
python -m wn check --schema --publish submission-received.json
python -m wn check --schema --publish empty-band.invalid.json
```

[The valid example](submission-received.json) passes both checks with exit code `0`. It has one record, two claims and two arrows.

[The semantic negative example](empty-band.invalid.json) adds only one control band, `extra-office`, with an empty `boundaries` array. The findings and their grounds are identical. WF-32 requires each band to contain at least one boundary. The checker returns exit code `1` and reports `WF-32 band extra-office holds no boundary`. The separate JSON Schema check rejects the same empty array at `/bands/1/boundaries` under `minItems: 1`, reporting `[] should be non-empty`.

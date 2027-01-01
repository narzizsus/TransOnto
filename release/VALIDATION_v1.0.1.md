# Release candidate validation (2027-01-01)

Base public main commit: `94eb1e4ef33c53b4f65a980da698b9161318bdd9`.
Original v1.0.0 tag: `9bb987281e6670c85ba9f46f8526de78bb31a52e` (unchanged).

RDFLib 7.6.0, Python 3.12. All six RDF files parse. The original main TTL and OWL each contained 887 triples but differed by 16 triples per serialization due to two mistyped predicate IRIs in RDF/XML. Replacing `exemptifiesRule` with `exemplifiesRule` and `madByExpert` with `madeByExpert` in RDF/XML makes the two graphs isomorphic. Turtle ontology unchanged. The combined KG changed only its descriptive metadata literal, not benchmark assertions or per-language data.

| Artifact | Triples |
| --- | ---: |
| ontology/transonto.ttl | 887 |
| ontology/transonto.owl | 887 |
| kg/kg_de.ttl | 4,109 |
| kg/kg_fr.ttl | 2,073 |
| kg/kg_en.ttl | 6,709 |
| kg/kg_all.ttl | 12,899 |
| ontology + KG union | 13,651 |

Per-language KG union contains 12,891 triples, all present in kg_all; the eight additional triples are graph-level metadata. The ontology/KG overlap is 135 triples. The KG contains 569 lexical entries, 569 Thai forms, 564 benchmark items and 564 gold labels. Original tagged Turtle ontology has 7 triples; merged with its KG it contains 12,906 triples. The old archive and this corrected snapshot must not be treated as interchangeable.

## Query execution against merged graph

| Query | Rows |
| --- | ---: |
| UC1_ambiguity | 5 |
| UC3_crl | 3 |
| UC4_explainability | 2 |
| UC5_coverage | 36 |
| UC6_errors | 40 |
| UC7_en_coverage | 12 |
| UC8_fr_additions | 14 |

All seven executed and returned rows. UC3 stored values EN 3/35, DE 4/35, FR 5/104 (CRL/readiness). Execution is not proof of linguistic correctness or that the original CRL arithmetic is reproducible. Earlier Phase 4 test results are historical, not this snapshot's validation.

Reproduce: `python tests/validate_release.py` (install RDFLib). Citation CFF 1.2.0 schema validation passed via cffconvert.

Benchmark-data clearance confirmed by the repository owner on 2027-01-01; release date/tag remain pending. No Zenodo DOI is required.

## RDF artifact SHA-256 hashes

```
dbc192b8a2cb169049beef2e5e34a2d327bfa8161b47af24bd4b1bda895d6e01  ontology/transonto.owl
ef4cfeaa419e4354427c2a6f27678bee9ac8640e7e71b41c2564425f7d44ca4e  ontology/transonto.ttl
9001ecdbc56b5c9fae050a786f6ec4113f78a583f59bea0aa07e64a3e876dd4c  kg/kg_all.ttl
566f9cff1396a9ec776465ae16097a57d0dd681b37e5e897913dc6ec37b5e561  kg/kg_de.ttl
dee59d17c8d8d00a0b91a0359f12a237e0dd82785a76b18ba46d4a0a4eb26af5  kg/kg_en.ttl
f4f7e0d641e8e0b2590793e880f692874c2e9ab50eb7fc657376b50dc178001f  kg/kg_fr.ttl
```

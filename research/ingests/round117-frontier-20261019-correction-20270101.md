# Round 117 ingest correction, 2027-01-01

This note corrects the [ingest JSON](round117-frontier-20261019.json) and
[report](round117-frontier-20261019.md) for issue #512. Both remain as filed.
See the [source note](../sources/round117-commodities-and-minerals/20270101-correction.md)
for corrections to the summaries in both reports.

## Four incorrect digests at publication

The table replaces only the four indicated `records[].sha256` values.
All 14 record files in commit `2da10d95a72146ee0c69cb91fe303348fbadb638`
match the target hashes in the corresponding Round 117 structured reviews.

| Record | SHA-256 at publication |
|---|---|
| [bainbridgeite-ndce](../../data/records/bainbridgeite-ndce.yaml) | `1d66ccdadabb1cb4eaadc2849cbeb422b2a07a1290d2073714a36b7e392ca08c` |
| [piilonenite-nd](../../data/records/piilonenite-nd.yaml) | `ea51cc5ca1cfa3a9493accd3be16c32e3c22b1a9d4030b3155a703703c1fb9d2` |
| [petrukite](../../data/records/petrukite.yaml) | `dbd70c2c58351a92ce407d0975d07efd9fd891ac91b84c00676e4c25eb2b620e` |
| [sakuraiite](../../data/records/sakuraiite.yaml) | `f1343d27b3aaa67fae019646cd8deb17aebc7e92c11628ca8c3c87629e19c1c7` |

The original mechanism counts stand. Adamsite-(Y), thomasclarkite-(Y) and
weeksite each have one abiotic mechanism. The other eleven records have none.
The whole catalogue then held 616 records and 592 mechanisms.

## Three subsequent revisions

The ingest correctly identifies the original bytes of these three records.
Commit `b9ef4149f461d261ee2c82a4f0ab1c7c6c023b57` changed them after publication.
Their mechanism counts stayed at zero. These later digests apply at `f5b6d30c0e61`.

| Record | SHA-256 after revision |
|---|---|
| [electrical-steel](../../data/records/electrical-steel.yaml) | `4bdb429a081ea86e470a7c6c6f2e2994eed18caaa8b2c72dcc7541d9d2a4b32e` |
| [silicon-carbide](../../data/records/silicon-carbide.yaml) | `d1b79510520a2d700f645c33344eacf37e29b80bc0dd0a4b0184ad860b408180` |
| [synthetic-graphite](../../data/records/synthetic-graphite.yaml) | `50cf7c12dfaff700205d346accacf70195159d308171d7080f89bb4da9ecec4f` |

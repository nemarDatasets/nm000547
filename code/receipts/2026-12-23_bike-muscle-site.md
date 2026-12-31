# sub-bike recordings are vastus lateralis muscle measurements

**Claim.** The sub-bike01..03 recordings (sheet Fig.9, outdoor bike riding) were measured on the vastus lateralis muscle, not the head, as the source article's abstract states; on `main` no README line or sub-bike sidecar says so.

`participants.tsv` `measurement_site` carries the same fact; sub-sat's `head` is the README's description of sheet Fig8 (head StO2 as the data channel).

**Source.**
- Article: Lacerenza et al. 2020, Biomed. Opt. Express, doi:10.1364/boe.403327 (PMC7587270), abstract as served by Europe PMC: `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1364/boe.403327&resultType=core&format=json`, saved on 2026-12-23, sha256 109f7c295d17562db4beaa6338027fadd8673d4db9a8ae80a176a15c7c4bab81. The README already ties sheet Fig.9 to this article's outdoor bike riding protocol.
- nm000547 `main`: 1d2ddb89b9cbefb4950b8872e72567179dcac162 (README.md, participants.tsv, every sub-bike `*_nirs.json` and `*_channels.tsv`). No annexed content was read.

**Method** (`2026-12-23_bike-muscle-site.py`, Python standard library): print the abstract sentence that mentions bike riding; search the files above for "muscle", "vastus", "thigh" or "quadriceps" (case-insensitive).

**Result.**

Abstract: "We also performed in-vivo measurements such as finger tapping (motor cortex monitoring), breath holding (prefrontal cortex monitoring and forearm muscle monitoring), and outdoor bike riding (vastus lateralis muscle monitoring), in order to test the system capabilities in evaluating both muscle and brain hemodynamics."

| file | mentions muscle / vastus / thigh / quadriceps |
|---|---|
| README.md | only the title ("... for brain and muscle hemodynamic monitoring") |
| participants.tsv | no |
| sub-bike01/nirs/sub-bike01_task-bikeriding_channels.tsv | no |
| sub-bike01/nirs/sub-bike01_task-bikeriding_nirs.json | no |
| sub-bike02/nirs/sub-bike02_task-bikeriding_channels.tsv | no |
| sub-bike02/nirs/sub-bike02_task-bikeriding_nirs.json | no |
| sub-bike03/nirs/sub-bike03_task-bikeriding_channels.tsv | no |
| sub-bike03/nirs/sub-bike03_task-bikeriding_nirs.json | no |

**Coverage.** README.md, participants.tsv and 6 of 6 sub-bike sidecars. The full text (PMC7587270) answered HTTP 500 at Europe PMC on 2026-12-23, so only the abstract was read.

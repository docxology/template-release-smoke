# Release smoke fixture interfaces

This repository is a documentation-only GitHub release target for the
[Template publishing orchestrator](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/scripts/publish/publish_project_release.py).
The fixture contains no package, CLI, workflow, or service implementation.

| Interface | Owner and contract |
| --- | --- |
| Manuscript input | The [ordered chapters](../manuscript/README.md), [configuration](../manuscript/config.yaml), preamble, and bibliography are the source read by Template. The configuration enables PDF and HTML. |
| Local pipeline | Template [Stage 03](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/scripts/pipeline/stage_03_render.py) renders the source and [Stage 04](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/scripts/pipeline/stage_04_validate.py) validates it. Both take `--project working/template-release-smoke` with the recorded fixture mounted in the renderer workspace. |
| Local artifacts | In the detached fixture's `output/`, the PDF and HTML are `pdf/template-release-smoke_combined.pdf` and `web/index.html`. `reports/validation_report.json` records the checks and `reports/rendered_provenance.json` binds the rendered outputs to the inputs. |
| Remote GitHub target | The upstream release CLI takes a Template project, release tag, and repository target. In the credentialed smoke workflow, the target is `docxology/template-release-smoke`. The upstream Template project supplies the release PDF. |
| Remote Zenodo deposit | The upstream publishing path can create or version a test deposit and cross-link it with GitHub. It is part of the upstream smoke workflow. Release and deposit records are disposable test artifacts. |

Use the [local verification guide](../verification.md) for documentation
changes. The [upstream smoke record](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/docs/guides/publishing-guide.md)
contains historical credentialed examples. Follow the upstream repository's
release and access rules for any remote run. Do not cite fixture test releases
or deposits.

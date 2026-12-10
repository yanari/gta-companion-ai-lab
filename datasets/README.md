# datasets/

Text labels and manifests (JSONL or CSV) used by the experiments.

- **Never** put images here. The `.gitignore` blocks them, but don't rely on that alone.
- Images are referenced by a path **relative** to `GTA_COMPANION_DATA_DIR`, for example `observations/images/abc123.png`.
- Each label file must say, in a README or a header, who labeled it, when and with which rules.

Still empty: the first golden set is created in E01-B.

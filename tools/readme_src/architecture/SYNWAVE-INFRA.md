## Component list

```bash
python scripts/sbom.py <checkout> --out sbom.cdx.json [--advisories advisories.json]
```

A CycloneDX 1.5 list of what `package-lock.json`, `Cargo.lock` and `pyproject.toml` declare, without network or key. Licences are only what the lock
file carries (npm); a component without one is counted. Without an advisories file the list says "not checked". It helps the documentation of a
release; it does not prove conformity.

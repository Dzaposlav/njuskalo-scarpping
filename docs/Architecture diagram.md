

```mermaid
graph TD
    A[Config: API Keys, Base URL, Filters] --> B[Crawler: Selenium Driver]
    B --> C[Paginate Listings: Fetch URLs]
    C --> D[Visit Listing: Get Raw Data]
    D --> E[Save Raw: Temp Files/JSON]
    E --> F[Extractor: Parse HTML Fields]
    F --> G[LangExtract: LLM on Description]
    G --> H[Merge & Validate: Pydantic Schema]
    H --> I[Output: CSV/JSON with Timestamp]
    J[Error Handling: CAPTCHA, Retries, Logging] -.-> B
    J -.-> D
    J -.-> G
```
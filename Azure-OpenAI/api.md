# Azure OpenAI API Endpoints - Testing Log

## Endpoint Information

| Property | Value |
|----------|-------|
| **Endpoint** | `{Config.AZURE_OPENAI_ENDPOINT}` |
| **API Version** | `2025-03-01-preview` |
| **Authentication** | API Key (via `api-key` header) |
| **Status** | ✅ Active |

---

## List Models Endpoint

### Request Details
- **Method**: GET
- **URL Pattern**: `{endpoint}/openai/models?api-version=2025-03-01-preview`
- **Headers**:
  - `api-key`: Azure OpenAI API Key
  - `Content-Type`: application/json
- **Response**: JSON array of available models

### Response Structure


```json
{
  "data": [
    {
      "id": "model-name",
      "object": "model",
      "status": "succeeded",
      "created_at": {
        "timestamp": 1691712000
      },
      "lifecycle_status": "generally-available|preview|deprecated",
      "capabilities": {
        "chat_completion": true,
        "completion": false,
        "embeddings": false,
        "fine_tune": false,
        "inference": true,
        "devtier_fine_tune": false
      },
      "deprecation": {
        "inference": {
          "timestamp": 1772582400
        }
      }
    }
  ]
}
```

**Timestamp Logic**: By default azure returns Unix timestamp, we can convert it to ISO 8601 format for better readbility. Example: -> "timestamp": 1772582400 -> "date": "2026-03-04T00:00:00+00:00"



**Related File**:  ``available_models.py`` Script to fetch and display models


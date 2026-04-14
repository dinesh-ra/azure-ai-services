# Azure OpenAI Integration

## Overview

This module contains utilities for interacting with Azure OpenAI services. An Azure OpenAI resource has been provisioned with 2 API keys and a dedicated endpoint.

## Setup

- **API Keys**: 2 keys generated for authentication
- **Endpoint**: Dedicated Azure OpenAI endpoint
- **Status**: Ready for integration and testing

## Tips (Before API creation)

- **Choose region carefully:** Some models are available only in specific regions — verify region availability before creating keys. See Microsoft region availability: [link](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/models-sold-directly-by-azure?view=foundry-classic&tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Check pricing first:** Review Azure OpenAI pricing to understand costs for the models you plan to use: [link](https://azure.microsoft.com/en-us/pricing/details/azure-openai/)
- **Set budget & alerts after creation:** In the Azure portal go to your Subscription → Cost Management → Budgets and create a budget with alerts to avoid unexpected charges.

## Model deployment
- Open your Azure-OpenAI service, in the dashboard one can see button "Go to Foundary portal"
- In the "Model catalog" section, you can see select a model (which must be available for your Region) and you can deploy it in couple of clicks.

## Available Scripts

### `available_models.py`
Fetches and saves all available models from your Azure OpenAI API in `data/available_models.json`.

```bash
uv run Azure-OpenAI/available_models.py
```

## Recommendations

> **Note:** Azure recommends using **Project Foundry** for:
> - Model customization & evaluation
> - Agent service capabilities
> - Foundry API access
> - Content understanding features

## Resources

- [Azure OpenAI Models API Documentation](https://learn.microsoft.com/en-us/rest/api/azureopenai/models/list?view=rest-azureopenai-2025-03-01-preview) (You can see list of api version here)
---
title: Supported AI models in GitHub Copilot
shortTitle: Supported models
allowTitleToDifferFromFilename: true
intro: 'Learn about the supported AI models in GitHub Copilot.'
versions:
  feature: copilot
category:
  - Learn about Copilot
redirect_from:
  - /copilot/using-github-copilot/using-claude-sonnet-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-claude-sonnet-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-claude-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-gemini-flash-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-gemini-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-openai-gpt-41-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-openai-o3-in-github-copilot
  - /copilot/using-github-copilot/ai-models/using-openai-o4-mini-in-github-copilot
  - /copilot/using-github-copilot/ai-models/supported-ai-models-in-copilot
  - /copilot/reference/ai-models/supported-ai-models-in-copilot
contentType: reference
---

GitHub Copilot supports multiple AI models, each with different strengths. Some prioritize speed and cost-efficiency, while others are optimized for accuracy, reasoning, or multimodal inputs. The right model depends on your task. For a side-by-side comparison to help you choose, see [AUTOTITLE](/copilot/reference/ai-models/model-comparison).

The models available to you depend on your Copilot plan and where you're using Copilot, such as GitHub.com or an IDE.

> [!NOTE]
> Model availability is subject to change. Some models may be replaced or updated over time.

For all of the default AI models, input prompts and output completions run through GitHub Copilot's content filters for harmful, offensive, or off-topic content, and for public code matching when enabled.

## Supported AI models in Copilot

This table lists the AI models available in Copilot, along with their release status.

{% rowheaders %}

| Model name                                             | Provider  | Release status             |
|--------------------------------------------------------|-----------|----------------------------|
| GPT-5.3-Codex| OpenAI | GA |
| GPT-5.4 nano[^gpt54nano]| OpenAI | GA |
| GPT-5.6 Luna| OpenAI | GA |
| GPT-5.6 Sol| OpenAI | GA |
| GPT-6 Astra| OpenAI | GA |
| GPT-6 Luna| OpenAI | GA |
| GPT-6 Sol| OpenAI | GA |
| GPT-6.1 Sol| OpenAI | GA |
| GPT-6.1 Terra| OpenAI | GA |
| GPT-6.2 Astra| OpenAI | GA |
| GPT-6.2 Sol| OpenAI | GA |
| GPT-6.3 Astra| OpenAI | GA |
| Claude Fable 5.1[^claude-fable-5]| Anthropic | GA |
| Claude Fable 5.2[^claude-fable-5]| Anthropic | GA |
| Claude Haiku 4.5| Anthropic | GA |
| Claude Haiku 5.5| Anthropic | GA |
| Claude Opus 4.8| Anthropic | GA |
| Claude Opus 5.5| Anthropic | GA |
| Claude Opus 5.6[^claude-fable-5]| Anthropic | GA |
| Claude Sonnet 4.6| Anthropic | GA |
| Claude Sonnet 5| Anthropic | GA |
| Claude Sonnet 5.5| Anthropic | GA |
| Claude Sonnet 5.6| Anthropic | GA |
| Gemini 4 Carbon| Google | GA |
| Gemini 4 Hydrogen| Google | GA |
| Gemini Helium| Google | GA |
| Gemini 4 Neon| Google | GA |
| MAI Code 2[^mai-models]| Microsoft | GA |
| MAI Code 2 Flash[^mai-models]| Microsoft | GA |
| Kimi K3.1 Pro| Moonshot AI | GA |
| Grok 4.5| xAI | GA |
| Grok 4.7| xAI | GA |

{% endrowheaders %}

[^claude-fable-5]: When Claude Fable 5.1, Claude Fable 5.2, or Claude Opus 5.6 is used, Anthropic retains data, including prompts and outputs, by default to operate safety classifiers that detect harmful use. Certain eligible Copilot Business and Copilot Enterprise customers may be approved for zero data retention (ZDR) access. To learn whether your organization qualifies, check your model policy settings or contact your GitHub account team. GitHub Support cannot determine eligibility or enable access. Customers who use Claude Fable 5.1, Claude Fable 5.2, or Claude Opus 5.6 with ZDR agree to use these models only for internal operations, including to develop and evaluate products for their own customers. They may not make the model endpoints or outputs available externally. Approval for access does not automatically enable Claude Fable 5.1 or Claude Fable 5.2. An enterprise or organization administrator must still enable each model before users can access it. For enterprises approved for ZDR, Claude Opus 5.6 follows your default model settings. Otherwise, an administrator must enable it. For more information, see [AUTOTITLE](/copilot/concepts/enterprise/default-availability#default-availability-of-models). Other Claude models, except for Claude Fable 5.1, Claude Fable 5.2, and Claude Opus 5.6, continue to operate under ZDR. To enable these models, see [AUTOTITLE](/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models).

## Supported AI models for Auto model selection and Copilot Fusion

This table lists the supported AI models for Auto model selection and Copilot Fusion. Available models may be limited by model policies. As the long term support model, GPT-5.3-Codex will be used in the event no other models are available. See [AUTOTITLE](/copilot/concepts/models/fallback-and-lts-models) and [AUTOTITLE](/copilot/concepts/models/auto-model-selection).

{% rowheaders %}

| Model | Provider |
| --- | --- |
| GPT-5.6 Luna | OpenAI |
| GPT-5.6 Sol | OpenAI |
| GPT-6 Astra | OpenAI |
| GPT-6 Luna | OpenAI |
| GPT-6 Sol | OpenAI |
| GPT-6.1 Sol | OpenAI |
| GPT-6.1 Terra | OpenAI |
| GPT-6.2 Astra | OpenAI |
| GPT-6.2 Sol | OpenAI |
| GPT-6.3 Astra | OpenAI |
| Claude Opus 5.5 | Anthropic |
| Claude Opus 5.6[^claude-opus-56-fusion] | Anthropic |
| Claude Sonnet 5 | Anthropic |
| Claude Sonnet 5.5 | Anthropic |
| Claude Sonnet 5.6 | Anthropic |
| MAI Code 2 | Microsoft |
| MAI Code 2 Flash | Microsoft |

{% endrowheaders %}

[^claude-opus-56-fusion]: In Copilot Fusion, Claude Opus 5.6 is only available for Copilot Business and Copilot Enterprise, subject to your model policies.

## Models with extended capabilities

The latest Copilot models support the following extended capabilities.

* **1 million token context window**: Allows the model to process significantly more content in a single session. This is useful when working across large codebases, long documents, or complex multi-file projects. When you select a supported model, you can choose between the default context size or the extended (1 million token) context.
* **Configurable reasoning levels**: Controls the depth of the model's reasoning process before it generates a response. When you select a supported model, you can choose which reasoning level you want to use. Higher reasoning levels can improve the quality of responses to complex problems.

Choosing a larger context window or higher reasoning will impact AI credits consumption; more tokens will be consumed, so more credits will be used. For this reason, we recommend that you use the regular context window and regular reasoning by default, selecting the larger context window and higher reasoning for more complex tasks only.

> [!NOTE]
> * The 1 million token context window is available in Visual Studio Code and Copilot CLI only.
> * Configurable reasoning levels are available in Visual Studio Code, Copilot CLI, and Copilot cloud agent.
> * Some models have extended capability pricing see [AUTOTITLE](/copilot/reference/copilot-billing/models-and-pricing#pricing-tables)

{% rowheaders %}

| Model | 1 million token context window | Configurable reasoning |
| --- | --- | --- |
| Claude Sonnet 4.6 | (icon: check) | (icon: check) |
| Claude Opus 4.8 | (icon: check) | (icon: check) |
| Claude Opus 5.5 | (icon: check) | (icon: check) |
| Claude Opus 5.6 | (icon: check) | (icon: check) |
| Claude Sonnet 5 | (icon: check) | (icon: check) |
| Claude Sonnet 5.5 | (icon: check) | (icon: check) |
| Claude Sonnet 5.6 | (icon: check) | (icon: check) |
| Claude Haiku 5.5 | (icon: check) | (icon: check) |
| Claude Fable 5.1 | (icon: check) | (icon: check) |
| Claude Fable 5.2 | (icon: check) | (icon: check) |
| GPT-5.3-Codex | (icon: check) | (icon: check) |
| GPT-5.6 Luna | (icon: check) | (icon: check) |
| GPT-5.6 Sol | (icon: check) | (icon: check) |
| GPT-6 Astra | (icon: check) | (icon: check) |
| GPT-6 Luna | (icon: check) | (icon: check) |
| GPT-6 Sol | (icon: check) | (icon: check) |
| GPT-6.1 Sol | (icon: check) | (icon: check) |
| GPT-6.1 Terra | (icon: check)  | (icon: check)  |
| GPT-6.2 Astra | (icon: check) | (icon: check) |
| GPT-6.2 Sol | (icon: check) | (icon: check) |
| GPT-6.3 Astra | (icon: check) | (icon: check) |
| Kimi K3.1 Pro | (icon: check) | (icon: check) |
| MAI Code 2 | (icon: check) | (icon: check) |
| MAI Code 2 Flash | (icon: check) | (icon: check) |

{% endrowheaders %}

## Supported AI models per client

The following table shows which models are available in each client.

{% rowheaders %}

| Model | GitHub.com | Copilot CLI | Visual Studio Code | Visual Studio | Eclipse | Xcode | JetBrains IDEs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Claude Haiku 4.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Haiku 5.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Opus 4.8 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Opus 5.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Opus 5.6 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Fable 5.1 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Fable 5.2 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Sonnet 4.6 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: x) | (icon: x) | (icon: x) |
| Claude Sonnet 5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Sonnet 5.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Sonnet 5.6 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini 4 Carbon | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini 4 Hydrogen | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini Helium | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini 4 Neon | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| MAI Code 2 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| MAI Code 2 Flash | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-5.3-Codex | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-5.4 nano[^gpt54nano] | (icon: x) | (icon: x) | (icon: x) | (icon: x) | (icon: x) | (icon: x) | (icon: x) |
| GPT-5.6 Luna | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: x) | (icon: x) | (icon: x) |
| GPT-5.6 Sol | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: x) | (icon: x) | (icon: x) |
| GPT-6 Astra | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6 Luna | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6 Sol | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.1 Terra | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.2 Astra | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.2 Sol | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.3 Astra | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Grok 4.5 | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Grok 4.7 | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Kimi K3.1 Pro | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |

{% endrowheaders %}

> [!NOTE]
> In Visual Studio Code you can add more models than those that are available by default with your Copilot subscription. See [AUTOTITLE](/copilot/how-tos/copilot-in-your-ide/chat-with-copilot/change-the-chat-model?tool=vscode#adding-more-models).

## Minimum IDE versions for recent models

Some Copilot models require minimum versions of supported IDEs or Copilot extensions or plugins. The table below lists the minimum versions known from changelog entries or provided release guidance. This information is tentative and subject to change as model support rolls out. For best results, keep your IDE and Copilot extension or plugin updated to the latest available version.

{% rowheaders %}

| Model                                                    | Visual Studio Code | Visual Studio | JetBrains IDEs | Xcode | Eclipse |
|----------------------------------------------------------|----------------------------------------------|------------------------------------------|----------------|-------|---------|
| Gemini 4 Carbon     | TBD | TBD                            | TBD | TBD | TBD |
| Gemini 4 Hydrogen   | TBD | TBD                            | TBD | TBD | TBD |
| Gemini Helium       | TBD | TBD                            | TBD | TBD | TBD |
| Gemini 4 Neon       | TBD | TBD                            | TBD | TBD | TBD |
| GPT-5.3-Codex        | `v1.104.1` | `17.14.19`                     | `1.5.61` | `0.45.0` | `0.13.0` |
| GPT-5.6 Luna         | `1.128.0` | TBD | TBD | TBD | TBD |
| GPT-5.6 Sol          | `1.128.0` | TBD | TBD | TBD | TBD |
| GPT-6 Astra         | `1.136.1` | `17.14.19` | TBD | TBD | TBD |
| GPT-6 Luna          | TBD | `17.14.19` | TBD | TBD | TBD |
| GPT-6 Sol           | TBD | `17.14.19` | TBD | TBD | TBD |
| GPT-6.1 Sol          | TBD | `17.14.19` | TBD | TBD | TBD |
| GPT-6.1 Terra        | TBD | TBD | TBD | TBD | TBD |
| GPT-6.2 Astra        | TBD | TBD | TBD | TBD | TBD |
| GPT-6.2 Sol          | TBD | TBD | TBD | TBD | TBD |
| GPT-6.3 Astra        | `v1.148` | `17.14.19` | TBD | TBD | TBD |
| Claude Opus 5.5      | TBD | `17.14.6` | TBD | TBD | TBD |
| Claude Opus 5.6      | TBD | TBD | TBD | TBD | TBD |
| Claude Sonnet 5  | `v1.124` | `17.14.6` | TBD | TBD | TBD |
| Claude Sonnet 5.5 | TBD | `17.14.6` | TBD | TBD | TBD |
| Claude Sonnet 5.6 | TBD | TBD | TBD | TBD | TBD |
| Claude Haiku 5.5  | TBD | TBD | TBD | TBD | TBD |
| Claude Fable 5.1    | TBD | TBD                    | TBD | TBD | TBD |
| Claude Fable 5.2    | TBD | TBD                    | TBD | TBD | TBD |
| Kimi K3.1 Pro | `v1.148` | `17.14.22` or `18.1.0` | TBD | TBD | TBD |
| MAI Code 2          | TBD | `17.14.6` | TBD | TBD | TBD |
| MAI Code 2 Flash    | TBD | `17.14.6` | TBD | TBD | TBD |
| Grok 4.5             | TBD | `17.14.19` | TBD | TBD | TBD |
| Grok 4.7             | TBD | `17.14.19` | TBD | TBD | TBD |

{% endrowheaders %}

> [!NOTE]
>
> * For GPT-5.3-Codex in Visual Studio Code, `v1.108` and later provide improved prompting and response quality.
> * "No minimum listed" means the reviewed changelog or release guidance did not specify a minimum version, not that all older versions are supported.
> * Even when a model appears in the model picker on older supported versions, prompting and model behavior may work best with the latest IDE and Copilot extension or plugin versions.

## Supported AI models per Copilot plan

The following table shows which AI models are available in each Copilot plan. For more information about the plans, see [AUTOTITLE](/copilot/get-started/plans).

> [!NOTE] Copilot Student and Copilot Free users have access to models through auto model selection only.

{% rowheaders %}

| Available models                               | Copilot Pro  | Copilot Pro+ | Copilot Max | Copilot Business | Copilot Enterprise |
|---------------------------------------------------------|-------------------------------------------------|-----------------------------------------------------|------------------------------------------------|-----------------------------------------------------|-------------------------------------------------------|
| Claude Haiku 4.5[^claude-haiku-45-plans] | (icon: check) | (icon: check) | (icon: x) | (icon: x) | (icon: x) |
| Claude Haiku 5.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Opus 4.8[^claude-opus-48-plans] | (icon: x) | (icon: check) | (icon: x) | (icon: x) | (icon: x) |
| Claude Opus 5.5 | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Opus 5.6[^claude-fable-5] | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Fable 5.1[^claude-fable-5] | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Fable 5.2[^claude-fable-5] | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Sonnet 4.6[^claude-sonnet-46-plans] | (icon: check) | (icon: check) | (icon: x) | (icon: x) | (icon: x) |
| Claude Sonnet 5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Sonnet 5.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Claude Sonnet 5.6 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini 4 Carbon | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini 4 Hydrogen | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini Helium | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Gemini 4 Neon | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-5.3-Codex | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-5.4 nano[^gpt54nano] | (icon: x) | (icon: check) | (icon: check) | (icon: x) | (icon: x) |
| GPT-5.6 Luna | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-5.6 Sol | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6 Astra | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6 Luna | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6 Sol | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.1 Sol | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.1 Terra | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.2 Astra | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.2 Sol | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| GPT-6.3 Astra | (icon: x) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Grok 4.5 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Grok 4.7 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| Kimi K3.1 Pro | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| MAI Code 2 | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |
| MAI Code 2 Flash | (icon: check) | (icon: check) | (icon: check) | (icon: check) | (icon: check) |

{% endrowheaders %}

[^gpt54nano]: GPT-5.4 nano is currently only available in the Codex Visual Studio Code extension (Copilot Pro+ only) and is not available in Copilot Chat.

[^claude-sonnet-46-plans]: Claude Sonnet 4.6 was retired on September 1, 2026, but remains available to individual Copilot subscribers on annual Copilot Pro and Copilot Pro+ plans. It is not available to subscribers on monthly plans.

[^claude-opus-48-plans]: Claude Opus 4.8 was retired on November 16, 2026, but remains available to individual Copilot subscribers on annual plans. It is not available to subscribers on monthly plans.

[^claude-haiku-45-plans]: Claude Haiku 4.5 was retired on December 14, 2026, but remains available to individual Copilot subscribers on annual Copilot Pro and Copilot Pro+ plans. It is not available to subscribers on monthly plans.

> [!NOTE]
> * If you're an organization or enterprise owner, you can enable or restrict access to specific models for your members. See [AUTOTITLE](/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models#setup-for-organization-and-enterprise-plans).

## Fallback and long-term support (LTS) models

For more information about fallback and LTS models, see [AUTOTITLE](/copilot/concepts/models/fallback-and-lts-models).

## Evaluation models

GitHub Copilot offers access to evaluation models.

> [!IMPORTANT]
> * Testing revealed evaluation models may perform worse than other models on security-related, or other categories of prompts.
> * Users should always carefully review and validate code, including code security, using a range of models and with a thorough human review before incorporating suggestions into production.

Evaluation models may appear in the product with codenames rather than official model or provider names. These models come from or are fine-tuned by one or more of the following providers: Microsoft, OpenAI, Anthropic, and Google. Data handling for each provider is limited to GitHub's existing agreement with that provider, and evaluation models undergo GitHub and Microsoft testing and verification before release.

Evaluation models may be added, updated, or removed without notice. Availability and rate limits may differ from generally available models.

Access to evaluation models in auto model selection  for users Copilot plans for individuals is governed by a policy. To disable evaluation models:

1. In the upper-right corner of any page on GitHub, click your profile picture, then click **(icon: gear) Settings**.
1. At the top of the page, click **(icon: copilot) AI controls**.
1. For the **Evaluation models in Copilot auto model selection** setting, select **Disabled** from the dropdown.

[^mai-models]: MAI models are continuously improving models. Performance and behavior may evolve over time as new checkpoints are released.

## Utility models

Utility models power background features across surfaces, and cannot be disabled or selected in the model picker. See [AUTOTITLE](/copilot/concepts/models/utility-models).

## Models eligible for default enablement

For enterprises on a Copilot Business or Copilot Enterprise plan, a policy controls whether unconfigured generally available (GA) models are enabled or disabled by default. See [AUTOTITLE](/copilot/concepts/enterprise/default-model-availability).

The default policy applies to models that you have not explicitly configured. These models are indicated in your enterprise or organization's model settings with the **Delegate to Default Policy** label. When a new model is released, it inherits the default until you explicitly configure it.

The following models are **not** in scope. They are disabled by default, regardless of your "Default availability" policy setting.

* Pre-GA models
* Open weight models (DeepSeek, Kimi K3.1 Pro)
* Models that are not covered by GitHub's data retention agreement (Claude Fable 5.1, Claude Fable 5.2)
* Claude Opus 5.6, unless your enterprise has been approved for zero data retention (ZDR) access. For approved enterprises, Claude Opus 5.6 follows your default policy.
* For enterprises that have restricted models to data-resident or FedRAMP-compliant models, any models that do not respect these policies

## Text watermarking

To support transparency about AI-generated content, Copilot uses text watermarking from model providers for text that models generate. A text watermark is an imperceptible signal embedded in the generated text. People can't see it, but detection tools can use it to identify the text as AI-generated.

Each model provider applies its own watermarking technique, so the tools that can detect a watermark vary by provider. Because the watermark is part of the text itself, substantially editing, paraphrasing, or translating the text can weaken or remove it.

Not all Copilot output is watermarked. For example, output from some models and utility models, and next edit suggestions, might not include a watermark.

For information about provenance signals on images that Copilot generates, see [AUTOTITLE](/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/image-generation#content-provenance-and-safety).

## Model support

If a particular model seems unavailable, refer to the model vendor's support page for the latest information about its availability. If more than one model from different vendors is unavailable, contact [GitHub Support](https://support.github.com) or refer to the [GitHub status page](https://www.githubstatus.com/) for additional information.

## Model retirement history

The following table lists AI models that are retired or scheduled for retirement from Copilot, along with their retirement dates and suggested alternatives.

{% rowheaders %}

| Model name                                                  | Retirement date             | Suggested alternative             |
|-------------------------------------------------------------|-----------------------------|-----------------------------------|
| Kimi K3 | 2026-12-18 | Latest Kimi model |
| MAI-Code-1.1-Flash | 2026-12-18 | Latest MAI Code Flash model |
| Claude Fable 5 | 2026-12-14 | Latest Claude Fable model |
| Claude Haiku 4.5[^claude-haiku-45-annual] | 2026-12-14 | Latest Claude Haiku model |
| Gemini 3.8 Flash | 2026-12-14 | Gemini 4 Hydrogen |
| Gemini 4 Argon | 2026-12-14 | Gemini 4 Carbon |
| Grok 4.6 | 2026-12-14 | Latest Grok model |
| Claude Opus 4.8 (fast mode) (preview) | 2026-11-30 | Latest Claude Opus model |
| Claude Opus 4.8[^claude-opus-48-annual] | 2026-11-16 | Latest Claude Opus model |
| Claude Opus 5 | 2026-11-16 | Latest Claude Opus model |
| GPT-5.6 Terra | 2026-11-16 | Latest GPT Terra model |
| Gemini 3.7 Flash | 2026-10-19 | Latest Gemini Flash model |
| GPT-5 mini | 2026-10-19 | Latest GPT Luna model |
| GPT-5.4 | 2026-10-19 | Latest GPT Sol model |
| GPT-5.4 mini | 2026-10-19 | Latest GPT Luna model |
| GPT-5.5 | 2026-10-19 | Latest GPT Sol model |
| Claude Opus 4.7 | 2026-10-02 | Latest Claude Opus model |
| Gemini 3.5 Flash | 2026-10-02 | Latest Gemini Flash model |
| Gemini 3.6 Flash | 2026-10-02 | Latest Gemini Flash model |
| Kimi K2.7 Code | 2026-10-02 | Latest Kimi model |
| MAI-Code-1-Flash | 2026-09-10 | Latest MAI-Code model |
| Claude Opus 4.5 | 2026-09-01 | Latest Claude Opus model |
| Claude Opus 4.6 | 2026-09-01 | Latest Claude Opus model |
| Claude Sonnet 4.5 | 2026-09-01 | Latest Claude Sonnet model |
| Claude Sonnet 4.6[^claude-sonnet-46-annual] | 2026-09-01 | Latest Claude Sonnet model |
| Gemini 3.1 Pro | 2026-09-01 | Latest Gemini Flash model |
| Raptor mini | 2026-09-01 | Latest MAI-Code model |
| Gemini 2.5 Pro | 2026-07-31 | Latest Gemini Flash model |
| Gemini 3 Flash | 2026-07-31 | Latest Gemini Flash model |
| Claude Opus 4.6 (fast mode) (preview) | 2026-06-29 | Latest Claude Opus model in fast mode |
| GPT-5.2 | 2026-06-05 | Latest GPT model |
| GPT-5.2-Codex | 2026-06-05 | Latest GPT Codex model |
| GPT-4.1 | 2026-06-01 | Latest GPT model |
| Grok Code Fast 1 | 2026-05-15 | Latest GPT mini model |
| Claude Sonnet 4 | 2026-05-01 | Latest Claude Sonnet model |
| GPT-5.1 | 2026-04-15 | Latest GPT Codex model |
| GPT-5.1-Codex | 2026-04-01 | Latest GPT Codex model |
| GPT-5.1-Codex-Max | 2026-04-01 | Latest GPT Codex model |
| GPT-5.1-Codex-Mini | 2026-04-01 | Latest GPT Codex model |
| Gemini 3 Pro | 2026-03-26 | Latest Gemini Flash model |
| Claude Opus 4.1 | 2026-02-17 | Latest Claude Opus model |
| GPT-5 | 2026-02-17 | Latest GPT model |
| GPT-5-Codex | 2026-02-17 | Latest GPT Codex model |
| Claude Sonnet 3.5 | 2025-11-06 | Latest Claude Haiku model |
| Claude Opus 4 | 2025-10-23 | Latest Claude Opus model |
| Claude Sonnet 3.7 | 2025-10-23 | Latest Claude Sonnet model |
| Claude Sonnet 3.7 Thinking | 2025-10-23 | Latest Claude Sonnet model |
| Gemini 2.0 Flash | 2025-10-23 | Latest Gemini Flash model |
| o1-mini | 2025-10-23 | Latest GPT mini model |
| o3 | 2025-10-23 | Latest GPT model |
| o3-mini | 2025-10-23 | Latest GPT mini model |
| o4-mini | 2025-10-23 | Latest GPT mini model |

{% endrowheaders %}

[^claude-sonnet-46-annual]: Claude Sonnet 4.6 remains available to individual Copilot subscribers on annual plans. The retirement of Claude Sonnet 4.6 does not apply to these subscribers.

[^claude-opus-48-annual]: Claude Opus 4.8 remains available to individual Copilot subscribers on annual plans. The retirement of Claude Opus 4.8 does not apply to these subscribers.

[^claude-haiku-45-annual]: Claude Haiku 4.5 remains available to individual Copilot subscribers on annual Copilot Pro and Copilot Pro+ plans. The retirement of Claude Haiku 4.5 does not apply to these subscribers.

## Next steps

* To get up and running with Copilot, see [AUTOTITLE](/copilot/get-started/quickstart-for-using-github-copilot-on-github-com) and [AUTOTITLE](/copilot/get-started/quickstart-for-using-github-copilot-in-your-ide) .
* To configure which models are available to you, see [AUTOTITLE](/copilot/how-tos/copilot-on-github/set-up-copilot/configure-access-to-ai-models).
* To learn more about Responsible Use and Responsible AI, see [Copilot Trust Center](https://copilot.github.trust.page/) and [AUTOTITLE](/copilot/responsible-use).

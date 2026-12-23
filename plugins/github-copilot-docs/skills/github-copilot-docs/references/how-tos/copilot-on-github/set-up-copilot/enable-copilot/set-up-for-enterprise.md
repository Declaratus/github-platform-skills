---
title: Setting up GitHub Copilot for your enterprise
shortTitle: Set up for enterprise
intro: 'Prepare policies, spending controls, and access to roll out GitHub Copilot across your enterprise.'
product: 'Copilot Business, Copilot Enterprise, or the Copilot access plan for eligible enterprises'
permissions: Enterprise owners
versions:
  feature: copilot
redirect_from:
  - /copilot/github-copilot-enterprise/enabling-github-copilot-enterprise-features
  - /copilot/github-copilot-enterprise/overview/enabling-github-copilot-enterprise
  - /copilot/github-copilot-enterprise/overview/enabling-github-copilot-enterprise-features
  - /copilot/setting-up-github-copilot/setting-up-github-copilot-for-your-enterprise
  - /copilot/get-started/setting-up-github-copilot/setting-up-github-copilot-for-your-enterprise
  - /copilot/how-tos/set-up/setting-up-github-copilot-for-your-enterprise
  - /copilot/how-tos/set-up/set-up-for-enterprise
contentType: how-tos
category:
  - Configure Copilot
docsTeamMetrics:
  - ai-governance
  - enterprise-onboarding
---

## Choose a billing model

Before enabling Copilot, choose the billing model that fits your enterprise's needs. Copilot Business and Copilot Enterprise include a usage allowance, while Copilot access for eligible enterprises bills metered usage from the first use. See [AUTOTITLE](/copilot/get-started/plans).

## Enable GitHub Copilot

**Enterprise owners** can set up Copilot and control access across their enterprise. Activation depends on the plan:

* For **Copilot access**, contact your GitHub or Microsoft account team to activate access for a new enterprise or an existing enterprise without a Copilot Business or Copilot Enterprise plan. If your enterprise already uses Copilot Business or Copilot Enterprise, see [AUTOTITLE](/copilot/get-started/whats-changing-with-github-enterprise-and-copilot) to check eligibility and learn how to schedule a transition.

* For **Copilot Business or Copilot Enterprise on GitHub.com**, if you pay by credit card or PayPal, you can [subscribe here](https://github.com/github-copilot/purchase?ref_product=copilot&ref_type=purchase&ref_style=button&utm_source=reusable-subscribe-enterprise-doc-purchase&utm_medium=docs&utm_campaign=universe-2026).

   Self-service sign up for Copilot Business and Copilot Enterprise can roll out gradually, even for paid enterprises. If you see "Copilot activation isn't currently available for this enterprise," check back later. This notice will disappear when activation becomes available for your enterprise.

   >[!NOTE] If you are currently in a trial of GitHub Enterprise Cloud, you must convert to a paid enterprise before you can purchase GitHub Copilot.

* For **Copilot Business or Copilot Enterprise with any other payment method or on GHE.com**, [contact GitHub's Sales team](https://github.com/enterprise/contact?ref_product=copilot&ref_type=engagement&ref_style=text&utm_source=reusable-subscribe-enterprise-contact-sales&utm_medium=docs&utm_campaign=universe-2026).

## Set policies

You will use enterprise policies to manage two aspects of governance:

* **Availability**: Which Copilot features, models, and MCP servers are available in your enterprise?
* **Controls**: What restrictions apply to these features? For example, will you exclude certain files or block suggestions matching public code?

Generally, enterprise owners can either set each policy for the whole enterprise or "let organizations decide." With the latter option, users are subject to the policy of the organization where they receive their Copilot license or to the default defined in your "Policies for enterprise-assigned users" setting.

To manage policies, see [AUTOTITLE](/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-enterprise-policies).

## Set spending controls

Before users begin consuming AI credits, set per-user budgets and spending limits. Per-user budgets govern total consumption. Spending limits govern metered charges, which begin after pool exhaustion on Copilot Business and Copilot Enterprise, or from first use with Copilot access.

Enable **Stop usage when budget limit is reached** on spending limits to enforce them. See [AUTOTITLE](/copilot/tutorials/budgets/getting-started-with-budget-controls).

The **AI credits paid usage** policy in your enterprise's AI Controls settings is enabled by default for all billing models. With Copilot access through GitHub Enterprise Cloud or as Copilot Standalone, it must remain enabled for features that consume credits because all credit-consuming usage is paid usage.

## Configure networking

If your corporate network restricts users' traffic, add the required URLs to the allowlist for your firewall or proxy. See [AUTOTITLE](/copilot/reference/copilot-allowlist-reference).

If you route traffic via a proxy server, you may need to ask users to configure proxy settings in their environment. You may also need to install custom certificates on your users' machines. For more information, see [AUTOTITLE](/copilot/concepts/security-governance-and-network-settings/network-settings).

If your enterprise is on GHE.com, users will also need to configure their environment to authenticate from their development environment. See [AUTOTITLE](/copilot/how-tos/copilot-in-your-ide/set-up-copilot/authenticate-to-ghecom).

## Assign licenses

Each user needs an assigned Copilot seat, even when access has no incremental charge. GitHub Enterprise Cloud and Copilot assignments remain separate.

Choose an assignment route for your enterprise's plan:

* **Copilot access**: Enterprise owners assign access to individuals, enterprise teams, or organizations. This applies for users who receive access through GitHub Enterprise Cloud and as Copilot Standalone.
* **Copilot Business**: Enterprise owners can assign licenses directly to users or enterprise teams.
* **Copilot Business or Copilot Enterprise through organizations**: Enterprise owners enable organizations, then organization owners assign licenses to members. Enterprise owners choose the plan for each organization.

For instructions, see [AUTOTITLE](/copilot/how-tos/administer-copilot/manage-for-enterprise/manage-access/grant-access).

## Help developers get started

After developers receive a seat, ask them to sign in with the GitHub account that has access to Copilot through your enterprise. Share a quickstart for their first task:

* **IDE**: Developers can ask a question about their code in their editor. See [AUTOTITLE](/copilot/get-started/quickstart-for-using-github-copilot-in-your-ide).
* **Copilot app**: If your policies allow the GitHub Copilot app, developers can start an agent session to make a small code change. See [AUTOTITLE](/copilot/get-started/quickstart-copilot-app).

## Review usage and spending

After rollout, check your AI usage dashboard at least monthly:

* Compare consumption with your approved spending limits.
* Identify users who are blocked or need different budgets.
* Adjust controls as usage changes.

For guidance on tuning budgets using historical consumption, see [AUTOTITLE](/copilot/tutorials/budgets/optimizing-your-budget-configuration).

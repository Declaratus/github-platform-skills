---
title: Enabling public monitoring for your enterprise
shortTitle: Enable public monitoring
intro: 'Start detecting secrets your enterprise members leak in public repositories outside your enterprise''s boundaries.'
versions:
  feature: secret-scanning-public-monitoring
permissions: Enterprise owners, enterprise security managers, and users with permission to manage enterprise security products can enable public monitoring for their enterprise.
contentType: how-tos
docsTeamMetrics:
  - secret-protection
category:
  - Secure at scale
---

## Prerequisites

Before enabling public monitoring, ensure your enterprise has one of the following:

* An active GitHub Secret Protection trial
* A paid license for GitHub Advanced Security or GitHub Secret Protection

If your enterprise pays for secret scanning through metered billing, it must have at least one license for either product in use. Enable Secret Protection on at least one private or internal repository with a committer who was active in the past 90 days. Public repositories don't count toward metered license usage. Activity in archived repositories doesn't count toward the active committer requirement.

Enterprises with volume/subscription licenses don't need to have a license in use to enable public monitoring. See [AUTOTITLE](/billing/concepts/product-billing/github-advanced-security).

If your enterprise uses GitHub Enterprise Cloud with data residency, we strongly recommend configuring at least one verified domain. Verified domain matching is the only way public monitoring can attribute secrets to your enterprise. See [AUTOTITLE](/admin/configuring-settings/configuring-user-applications-for-your-enterprise/verifying-or-approving-a-domain-for-your-enterprise).

> [!NOTE]
> A verified domain isn't required to enable public monitoring. For enterprises not using GitHub Enterprise Cloud with data residency, configuring one is optional, but it provides full attribution coverage. See [AUTOTITLE](/code-security/concepts/secret-security/public-monitoring#attribution-methods).

## Enabling public monitoring

{%- ifversion ghes %}
1. In the top-right corner of GitHub Enterprise Server, click your profile picture, then click **Enterprise settings**.
{%- else %}
1. Navigate to your enterprise. For example, from the [Enterprises](https://github.com/settings/enterprises?ref_product=ghec&ref_type=engagement&ref_style=text) page on GitHub.com.
{%- endif %}
1. At the top of the page, click (icon: gear) **Settings**.
1. In the left sidebar, click **(icon: codescan) Advanced Security**.
1. Under "Additional Settings," toggle **Public monitoring**.

# AI and security

As an organization admin you decide which AI key pays for your organization's work, see what it spends, and sign in with a second step that keeps the organization safe.

## The organization's AI key

Open the organization's page and its **AI** tab (**Organization › AI**). Only the organization's admins see it.

Without a key of its own, the organization's AI work runs on ACME's key, up to a monthly allowance. With its own key, its AI work is billed to that key, with the models it chooses, and the allowance no longer applies. A person's own key still comes first for their own work, job by job.

1. Under **Organization AI keys**, choose **Add a key**.
2. Choose the **Provider**, paste the key under **API key**, and give it a name under **Label (optional)** if you like.
3. Choose **Save key**. It is in use for the organization's questions at once (its **Questions** switch is on).

Keys are stored encrypted, and only their last 4 characters are ever shown. Models, Test, Copy, Rename and Delete work as for your own key: see [AI keys and costs](../project-managers/ai-keys-and-costs.md).

### A job on its own key

With two or more of the organization's keys saved, the card also shows **Each job's key**: a row for each AI job (**Checks as you write**, **Drafting**, **Chat**, **Batch review** and **Imports**), each reading **The key in use** until you choose one of the organization's keys for it. A job given to a key uses that key's model for it; every other job uses the key whose **Questions** switch is on. Under the rows, a dimmed line names each job you have given to another key. How it works, step by step: [Give a job to another key](../project-managers/ai-keys-and-costs.md#give-a-job-to-another-key).

![Organization › AI: the organization's keys with Each job's key under them.](../../assets/en/ai-and-security-org-job-keys.png)

Project managers who are not admins don't see the organization's key. In their project's **Project settings › AI** they see their own key and what the project spends.

## What the organization spends

The same tab shows **AI spending this month**: the total and number of calls, how much of ACME's allowance is used, the spend **By whose key** (**People's own keys**, **The organization's key**, **ACME's key**) and, under **By job**, what each job cost, and under **By model** what each model cost. Each project's manager sees the same for one project in its **Project settings › AI**.

![Organization › AI: this month's spend, then the organization's AI keys.](../../assets/en/ai-and-security-org-ai.png)

## Two-step sign-in

Organization admins sign in in two steps: after the email code, a code from an authenticator app. You set it up the first time you sign in as an admin, and you keep 10 recovery codes in case you lose your phone. How it works, step by step: [Sign in](../start/sign-in.md).

## The activity log

The editor keeps a log of the actions taken in your organization and its projects: who did what, and when. Entries are only ever added, never changed. The log has no page in the editor yet.

# AI keys and costs

Every AI job in the editor (checks, drafts, the chat, batch reviews, Fill, Clean up, imports) is paid for by an AI key. This page says whose key pays, how to add your own, and what a run costs before you start it.

## Whose key is used

The editor takes the first key it finds, in this order:

1. **Your own key**, if you have saved one in your settings. Your AI work is billed to it, with the models you choose.
2. **The organization's key**, if an org admin has saved one. The organization's AI work is billed to it.
3. **ACME's key**, up to a monthly allowance for each organization. Once an organization has its own key, the allowance no longer applies.

Keys are stored encrypted. Once saved, only a key's last 4 characters are ever shown, to anyone.

To see which keys your project uses, open **Settings › AI**. **Whose key is used** shows your own key and, for org admins, the organization's. **Your Settings** and **Organization page** take you to where each is kept.

## This month's spend

Under the keys, **AI spending on this project this month** shows the total and the number of calls, a bar with how much of ACME's allowance is used, the spend **By whose key**, and, under **By job**, what each job cost (such as **Checks as you write**, **Drafting**, **Chat** and **Batch review**). Org admins see the same for the whole organization on the organization's page: see [AI and security](../org-admins/ai-and-security.md).

!!! screenshot "ai-keys-spend"
    Settings › AI: Whose key is used, then this month's spend for the project.

## Add your own key

1. Open **Settings** and find **My AI keys**.
2. Choose **Add a key**.
3. Under **Provider**, choose the provider: Anthropic, OpenAI, OpenRouter, Google Gemini or xAI Grok.
4. Paste the key under **API key**, and give it a name under **Label (optional)** if you like.
5. Choose its models now or later (empty uses the provider's defaults), then choose **Save key**.

The key you save is the one in use: its **Questions** switch is on. You can save several keys, even several for one provider; turn **Questions** on for the one you want, and the others stop.

The ⋯ menu on each key has:

- **Models**: one model for every job, or one per job. Models ACME has verified are marked; you judge the others. Choose **Save models**.
- **Test**: makes a short call and says what it cost.
- **Copy**: another setup of the same key, to try other models.
- **Rename** and **Delete**.

**Verified** is on when ACME has verified every model the key uses.

## Background or now

Big AI runs tell you what they will cost before they start, and many offer two ways to run:

- **Background**: sent to the AI provider's background service at about half the price. You can close the page; the results come in when they are done, within a few hours (up to 24 for a batch review).
- **Now**: runs while you wait, at the full price; keep the page open until it's done.

For example:

- **Fill** shows **Now** with "About $3.10 · about 4 minutes" and **Background** with "About $1.55 · ready within a few hours", then **Fill now** or **Send to the background**. While a background fill waits, it says so, and **Check now** brings in what is done.
- **Clean up** shows "About $0.80 in the background or about $1.60 now", then **Start in the background** or **Start now**.
- A **Batch review** of more than 100 questions offers the batch at half price or now, each with its cost.

See [Clean up and Fill](clean-up-and-fill.md). If your key's provider has no half-price background service, the run goes now.

## When the allowance runs out

On ACME's key, a run that the allowance left this month can't cover is refused before anything is spent. The editor says how much the run needs and how much is left, and what you can do: run fewer chapters, wait until the allowance renews next month, or have your org admin add the organization's own key.

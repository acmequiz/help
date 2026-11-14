# AI in the editor

AI helps as you write: it checks what you save, drafts questions for you, and answers questions about the project in a chat. Nothing it suggests changes a question until you, or the team, accept it.

The AI's work is paid for by an AI key: your own if you have one, else your organization's, else ACME's within a monthly allowance. A key can also be given to one job, such as the checks, in **Each job's key** under your key. See [AI keys and costs](../project-managers/ai-keys-and-costs.md).

## The AI Agent tab

The editor's right-hand panel has an **AI Agent** tab with four views: **Chat**, **Checks**, **Drafts** and **Changes**. A count shows how many are open in each, and a dot marks a view with something new.

## Checks as you write

When you save a question, AI looks it over against the verse and the project's style. Anything worth a second look shows in **Checks**, with its kind: **Grammar**, **Answer**, **Reference**, **Type rule**, **Style**, **Prejump** or **Duplicate**.

1. Open **AI Agent › Checks**. **My checks** shows yours; **Everyone's** shows the team's.
2. For each one, choose **Use this** to save AI's fix as an edit, or **Suggest a fix** to ask AI for one first.
3. Choose **Dismiss** to take one off the list.

The fix you use is saved as your edit, and it waits for sign-off like any change.

To turn your checks off, open **Settings** and, under **AI**, uncheck **Check questions as I write**. Only your own checks stop; others' go on.

## Draft with AI

1. Click a verse in the Scripture text.
2. Choose **Draft with AI**, in the row above the questions, next to **Add question**. On a phone it wraps onto its own line under **Add question**.
3. Set **From verse** and **To verse**, or choose **Whole chapter**.
4. Choose **Choose types** and set how many of each type you want, then choose **Draft 6**.

**Draft with AI** shows only when you can write in the project and it has at least one question type that isn't a quote type. A project whose only types are quote types has no such button; those questions come from Quote Lists (see [Quote Lists](../project-managers/quote-lists.md)).

The drafts appear in **AI Agent › Drafts**. Nothing is saved yet: choose **Use** to put a draft in the form, change it as you like and save it as your own question. **Dismiss** removes one draft and **Dismiss all** removes them all. You can draft up to 20 at a time, on at most 10 verses.

With **Fill with AI** instead of **Choose types**, AI fills the verses to their goals: the new questions go straight into the list, marked as AI questions awaiting acceptance. Open one, edit it if you like, and choose **Accept** to send it for sign-off, or **Reject** to remove it.

![The Draft questions dialog with verses chosen and a count for each type.](../../assets/en/ai-draft.png)

## Ask AI in the chat

**AI Agent › Chat** is your own conversation with AI about this project: ask it to find weak or duplicate questions, check coverage, or make changes.

1. Type in **Ask AI…** and choose **Send**. While it works, **Stop** ends the answer.
2. When AI proposes changes, the answer shows them as a change set: choose **Preview** to look at it, or **Apply all 5**. If it only describes changes, **Make these a change set** asks it for one.
3. **New conversation** deletes this conversation and starts over; choose **Delete it** to confirm.

## Change sets

A change set is several changes AI proposes together, from the chat, a batch review or a fill. They wait in **AI Agent › Changes** until someone applies them.

1. Open the change set. Each question shows its change marked word by word.
2. Uncheck **Include this change** for the ones you don't want.
3. Choose **Apply 3 changes**. The changes become pending edits, under the project's usual sign-off rules. **Cancel this set** drops it with nothing applied.

An editor can apply up to 50 questions in one change set. A set of more than 10 questions needs one other editor's sign-off for each change, even in a project that needs none.

After applying, **Withdraw pending** takes back the changes still waiting for sign-off, and **Revert** puts back what was approved, as new pending edits.

## Batch review

Project managers can have AI review whole chapters, or the questions the filters show, at once. They start it with **Batch review** in **AI Agent › Changes**, and choose what to **Look for**: **Near-duplicates**, **Coverage gaps**, **Style drift** or **Text mismatches**. What it finds arrives in **Changes** as change sets, for anyone to preview and apply.

A large review can run in the background at half price, with results within 24 hours. While it waits, it shows **Waiting**; its results come in when someone opens the editor. See [AI keys and costs](../project-managers/ai-keys-and-costs.md).

## When AI can't run

If the allowance left this month can't cover a run, the editor refuses it before anything is spent and says what to do: choose fewer verses or chapters, wait for the allowance to renew next month, or ask your organization's admin to add the organization's own AI key. Other messages say when the AI provider is busy or a key was refused; try again shortly, or tell your project manager.

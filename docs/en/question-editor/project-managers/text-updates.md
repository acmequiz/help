# Text updates

When ACME brings in a newer revision of a translation's Scripture text, the projects on that translation can move to it. The project manager reviews what changed, with the questions on each changed verse, and then applies the whole update or ignores it.

Text updates are for project managers, organization admins and ACME.

## Know when one is ready

When a newer text is ready, a notice says **A Scripture text update is available for this project (2026-08-01 → 2026-10-15).**, with the dates of both revisions, and **Review it** opens the update. **Text updates** in Build's tools shows a dot while it waits.

By default nothing changes until you apply it: mid-season the text shouldn't change under people who already have their study material. To have updates applied as they come, check **Apply text updates automatically** in **Project settings › General**. It is off by default.

## Review and apply an update

1. Open **Build › Text updates**, or choose **Review it** on the notice. The page names the newer text and the one the project uses, and counts the changed verses and the questions on them.
2. Look over each changed verse: **Old / new text** side by side, and **Questions on the verse**. Each question says what applying will do to it:
    - **Regenerated**: a generated quote question, made again from the new text.
    - **Check**: a verbatim question or a hand-edited quote, flagged for you to check.
    - **Note**: another question on the verse; it gets a note.
3. Choose **Apply update**, read the confirmation and confirm. Editors see the new text at once, and the apps get it with the next release. This can't be undone.

![A text update ready to apply: the changed verses, old and new text, with their questions.](../../assets/en/text-updates-review.png)

When a revision changes no verse text, only formatting (headings, footnotes or Tags), the page says so: applying it changes no question.

To stay on the current text, choose **Ignore**. The notice goes away until a newer revision arrives, and you can still apply this one later.

## Check the questions afterward

After an update, the page lists **N questions to check after a text update**. **Check** means the verbatim wording may no longer match the text; **Note** means the verse changed and the question may be fine. Fix the ones that need it in the editor, then check them and choose **Mark selected reviewed**, or **Mark all reviewed**.

## Have AI update the questions

Instead of checking each question by hand, AI can compare the old and new wording of each changed verse and propose corrections:

1. Under **Have AI update the questions to check**, choose **Have AI update these questions**. The editor shows how many questions and the cost.
2. Over 100 questions, choose when it runs: in the background, at about half the price with results within a day, or now, while you wait. Each choice shows its price.
3. Choose **Start**.

AI's corrections come as change sets: **Preview changes** opens each in the editor, where you apply it, and then it goes through the usual sign-off. Background batches come back when you open the page again.

After a copy from another translation (see [Build and Start](build-start.md)), the same tool appears as **Update the questions from KJV to NIV** (the two translations' codes), for every copied question. When you're done, choose **Done updating; hide this**.

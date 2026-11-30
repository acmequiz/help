# General settings

**Project settings › General** is the first tab of a project's **Project settings**. It holds the project's own settings: its name, its dates, where its quote questions come from, and the four below. Project managers, organization admins and ACME can change them. Everyone else on the project doesn't see this tab.

Change what you need, then choose **Save**. Nothing can be changed once the project is archived.

The name, **Available from**, **Archive on** and **Quote list** are explained in [Create a project](create-a-project.md). The time of the morning email is in [Releases](releases.md).

## Status {#status}

**Status** says where the project is in its season. It tells editors, and everyone else, whether the project is open for writing.

- **Setup**: the project is being set up. Editors can read the text, but they can't write questions yet.
- **Editing**: editors write and sign off questions.
- **Published**: the project has had its first release.
- **Archived**: the project is read-only.

You don't pick most of these here:

1. A project moves from **Setup** to **Editing** with **Start editing** on its **Set up** page (see [Create a project](create-a-project.md)), not from this box.
2. A project becomes **Published** when you publish a release (see [Releases](releases.md)).
3. The one change you make here is to archive a project early: open **Status**, choose **Archived** and choose **Save**.

Archiving can't be undone: an archived project can't go back to any other status. The project also archives itself on its **Archive on** date; see [End of season](end-of-season.md).

## Sign-offs needed {#sign-offs}

**Sign-offs needed** is how many other people must look at a change before it counts. A new question, a change to one or a request to remove one waits until that many people have chosen **Sign off**. No one can sign off their own edit.

- The number runs from 0 to 10. A new project starts at 1.
- 0 means a saved edit is approved at once. Use it when one person works alone on the project, since no one else could sign off, and it applies to the project manager's own edits too.
- A larger number is stricter: 2 means two different people must agree on each change.
- Edits that are already waiting are counted against the new number the next time someone signs off on them.
- A set of more than 10 questions changed together by AI needs one other editor's sign-off, whatever this number says.

How people sign off is on [Review and sign off](../editors/review-and-sign-off.md).

## Words in a finish prompt {#finish-prompt-words}

A Finish question gives the quizzer the first words of a verse and asks them to finish it. **Words in a finish prompt** is how many of the verse's words are given. These first words are the question's lead.

- The number runs from 1 to 20. A new project starts at 5.
- Quote questions the editor makes from a Quote List take their lead from it. So do quote questions that Fill builds from the verse text. When an editor writes a quote question by hand, the form starts with this many words and the editor can change it for that question with **One word fewer** and **One word more**.
- A short lead can match the start of other verses. The more words you give, the more often the lead is unique in the text, and the less the quizzer has left to finish. A lead that isn't unique is flagged, as **Lead not unique** on [Quote Lists](quote-lists.md).
- Questions that are already made keep the words they have. To bring generated questions up to a new number, generate again and check **Also update existing generated questions** (see [Generate quote questions](quote-lists.md#generate-quote-questions)).

## Apply text updates automatically {#apply-text-updates}

Now and then ACME brings a newer revision of a translation's Scripture text. **Apply text updates automatically** decides what your project does when that happens.

- Unchecked (the starting setting): nothing changes until you review the update and apply it yourself. Mid-season the text shouldn't change under people who already have their study material.
- Checked: the update is applied as soon as ACME brings the new text, with no one reviewing it first. An archived project is left as it is.

Check it only when you want the newest text without a review step. Leave it unchecked to look over each changed verse and the questions on it first, as described on [Text updates](text-updates.md).

## Delete this project {#delete-project-card}

Organization admins and ACME see a red card at the bottom of this page for deleting the whole project. See [Delete a project](../org-admins/delete-a-project.md).

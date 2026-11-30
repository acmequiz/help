# Build and Start

The **Build** page is where you take a project from no questions to full coverage, ready to hand to the editors. Its first step, **1 Start**, decides where the questions come from: another project, a file, or nothing at all.

Build is for project managers, organization admins and ACME. Anyone else who opens it sees **Only the project manager builds the questions.**

## The Build page

Open the **Build** page. Beside the open page are two lists:

- **Build the questions**: the steps in order, **1 Start**, **2 Clean up**, **3 Remove kinds**, **4 Trim**, **5 Fill** and **Hand off**, which is done in Team.
- **Tools for any time**: **Change many at once**, **Possible duplicates**, **Reserve and removed**, **Text updates** and **Import history**.

Each item shows what it found. 1 Start says **Now** until the project has questions, then counts them. 2 Clean up says **Not cleaned yet**, **In the background**, or the day it was last cleaned. **Reserve and removed** counts the questions set aside, and **Text updates** shows a dot when **A text update is ready**.

The page itself, **Build the questions**, shows every step as a card with what it found and its buttons. Steps 3 to 5 are done right there; the others open their own pages. Run any step again whenever editing changes the questions.

On a phone the two lists are one drop-down above the page. Moving to another item saves your unsaved work first, or asks.

![The Build page: the step list and the tools at the left, the steps' cards beside them.](../../assets/en/build-start-steps.png)

## Choose how the project starts

While the project has no questions, **1 Start** offers three cards. Each one says what comes over, what you review, and whether it can be undone.

- **Copy**: this project gets its own copy of another project's questions, independent from then on.
- **Link**: this project starts with the same questions as another, and changes are suggested between them.
- **Import**: questions from a spreadsheet, a text file, a Word document or a PDF. **Go to Import** opens the import page: see [Import questions](import.md).

Copy and Link bring the books, the approved questions, the question types, the style guide and the collections. They don't bring people, assignments, milestones or targets. Generated quote questions aren't copied: this project makes its own from its Quote Lists.

To copy or link a whole project:

1. Choose **Copy a project** or **Link to a project**.
2. Under **From project**, choose the project. For Link, only projects in this project's translation can be chosen.
3. For Link, choose under **How changes flow**: **Master** or **Symmetric** (see below). This is fixed once the link is made.
4. Check any of the options:
    - **Remove quote questions**: leave the source's quote questions behind; this project makes or writes its own.
    - **Also copy its Quote Lists for these books**: into lists of the same name here, made if needed.
    - **Archive the source project when done**: the source becomes read-only. Only its project manager or ACME can archive it.
5. Read **What will happen**: how many questions come over, the books (they replace this project's books), and what happens to the types, the style guide and the collections.
6. Choose **Copy N questions** or **Link N questions**.

![The Start step with Copy chosen: the source project and its options, then the blue What will happen summary above the Copy 27 questions button.](../../assets/en/build-start-summary.png)

A Copy can't be undone as such: only ACME can empty a project (see [Remove all questions](import.md#remove-all-questions)). A question whose type this organization doesn't use goes to the Reserve, marked **No matching type**: bring it back and change its type, or purge it (see [Change many at once](change-many.md)).

## Copy or link more books

Once the project has questions, 1 Start shows how many it has, its linked books and **Copy or link books from another project…**. Use it to bring in one book at a time, for example last season's John.

1. Choose **Copy or link books from another project…**.
2. Under **From project**, choose the project, then **Copy** or **Link**.
3. Under **Books**, keep the books you want. Only books both projects have are offered.
4. Check the options you want, as above.
5. Choose **Preview**. Each book shows its questions and a **Result**: **Ready**, **This project already has questions for this book**, **Already linked** or **Was detached; only ACME can link it again**.
6. Choose **Copy** or **Link**.

A book is copied only into a book of this project that has no questions yet. Link needs the same translation in both projects: for any other source, Link is off and the dialog says **Linking needs the same translation.**

## The two link modes

**How changes flow** is chosen when the link is made, and never changes:

- **Master**: changes approved in the source project are suggested here. Changes made here never make work for the source; it can look at them and take one if it wants.
- **Symmetric**: changes approved in either project are suggested to the other. Each one accepts or rejects them in its own review.

How to work with a link from then on, and how to end it, is on [Linked projects](linked-projects.md).

## Move a set to another translation

While the project has no questions, its **Translation** can still change on 1 Start. To move a set of questions to another translation:

1. Choose the new translation under **Translation**.
2. Choose **Copy a project** and the project whose questions you want.

Link isn't possible across translations, so use Copy. The summary says which translation the questions were written for: after copying, review them against this project's text under **Text updates**.

## Copy from an older text revision

When the source project uses an older revision of the text than this one, Copy or Link says so before you go:

- If this project has no questions yet, it starts on the source's revision. The newer text is then offered as a text update, with the questions it affects.
- If it already has questions, the copied questions on the verses changed since then are listed under **Text updates** to check.

See [Text updates](text-updates.md).

## Clean up after a Copy or Link

Right after a Copy or Link, a card offers the next step: **Clean these N questions with AI**. It says what AI checks (grammar, style, the verse text, duplicates and jump words), the price, and what a fix means for a linked project:

- Copied questions are this project's own, so fixes change only this project.
- Linked symmetric: each fix you apply is offered to the other project as an outside suggestion.
- Linked from a master: the master project gets no work from your fixes.

**Open Clean up for John** (named with the books just copied) opens **2 Clean up** set to those books; see [Clean up and fill](clean-up-and-fill.md). **Later** puts the card away, and step 2 keeps **Not cleaned yet** for later.

After a copy from another translation, the card is two steps, in this order so they never propose the same edit twice: first **Open Text updates**, where AI updates the wording to this project's translation, then **Clean with AI**.

## Import history

**Import history** opens the list of past imports on 1 Start, where an import can be deleted until the first publish. See [Import questions](import.md).

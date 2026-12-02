# Quote Lists

Quote Lists are the passages quote questions are made from. They are on **Project settings › Quote Lists**.

Project managers and organization admins change the lists. Editors see them, read only, in the sidebar, as **Quote Lists**. Nothing can be changed while the project is archived, or locked after its last release.

How the project uses its lists is its **Quote list** setting: Yes (quote questions are generated from the lists), Suggested (the lists guide hand-written quote questions) or No. You choose it when you create the project, and can change it later in **Project settings › General**; see [Create a project](create-a-project.md).

## Lists quote questions come from, and study lists

Each list either gives the project its quote questions, or is a study list, kept for study materials only and marked **Study only**.

1. Choose **New list** and type its **Name**.
2. Check **Quote questions come from this list**, or leave it unchecked for a study list.
3. Choose **Create**.

You can rename an open list in **Name**, and check or uncheck the same box later. What the box means depends on the project's setting:

- Yes: the list's passages become quote questions. A passage on several lists still gets one question per form.
- Suggested: the list's verses are marked in the editor, and a quote question on a verse that is on no list gets a warning.
- No: quote questions can be on any verse, and every list is a study list.

To remove a list you no longer need, see [Delete a list](#delete-a-list).

## Delete a list {#delete-a-list}

Delete a list when you don't want its passages any more, for example a list you made by mistake. It goes, with all its passages, for good. Project managers and organization admins can delete lists, and not while the project is archived or locked after its last release.

1. Open the list you want to delete.
2. Choose **Delete list…**, above the list's passages. A window asks whether to delete the list by name and says how many passages go with it.
3. Choose **Delete list**, or **Cancel** to keep it. A green note says the list is deleted.

What to know:

- Deleting can't be undone. The list and its passages are gone, and nothing brings them back.
- Quote questions already made from the list stay. In a project set to Yes, the window says so: they stay until you generate again, and then the preview offers to remove them, so you can look at them first. See [Generate quote questions](#generate-quote-questions).
- A list in another project that was linked to this one is not deleted. It stops following this list. A list that is linked here can be deleted too; the list it came from is not touched.

## Add passages

A passage is 1 to 3 verses. Open a list; under **Add quotes** there are three ways:

1. **One passage**: pick the book, type the **Chapter** and **Verse**, choose how many **Verses**, and choose **Add**.
2. **From the text**: choose **Pick from the text…** and click verses in a chapter. A click adds a passage that starts there, or takes one off. Verses on the list are tinted, and a label marks where each passage starts and how many verses it has.
3. **From a file**: choose **Import mvs.txt**, then choose a file or paste the lines, and choose **Import**. Each line is four numbers separated by spaces: book, chapter, verse and number of verses, so `1 3 16 2` is 3:16-17 of the project's first book. The dialog lists the project's book numbers. Lines that don't fit are skipped and listed; passages already on the list are kept once.

Each passage's row shows how many quote questions come from it, or **None yet**. **Delete** takes a passage off. To see only the passages still without questions, check **Only quotes without quote questions (12)**.

![A list quote questions come from, with Add quotes, Generate quote questions and its passages.](../../assets/en/quote-lists-list.png)

## Generate quote questions {#generate-quote-questions}

In a project set to Yes, quote questions are generated from the lists and kept in step with them.

1. Open a list that quote questions come from and choose **Generate quote questions…**.
2. Under **Forms**, check the forms to make: **Quote**, **Finish**, **Finish and give the reference**. Uncheck a form to leave it for now, for example to put Finish questions in one collection and Quote questions in another. Each form's type and wording are on **Project settings › Question style** (see [Question style](question-style.md)).
3. Under **Put new generated questions in**, choose no collection (they stay Unassigned until someone puts them in one), one collection (all go there), or several (the same number in each, each form spread too).
4. To bring older generated questions up to the current wording and type, check **Also update existing generated questions**. To include questions edited by hand, also check **Also reset questions edited by hand to the recipe's wording**: their edits are lost.
5. Choose **Preview changes**. **Resync quote questions** lists what would be added, removed and updated. Nothing changes until you choose **Apply**; **Back** takes you to your choices.

After you change a list, generate again: it adds the questions the lists call for and removes the ones no list calls for any more. Questions edited by hand are kept.

When generated quote questions are out of date with the lists, a notice says so on the project's pages, with **Preview and apply the changes**. The project can't be published until they are in step again.

## Generated questions

- A generated question shows **Generated** as its state, and records the passage and form it came from.
- Editing a generated question makes it an ordinary question: the list won't generate it again or remove it. The editor says so when you start editing.
- **Lead not unique** on a passage means its Finish question's first words also begin another passage of the same kind on the lists. The question keeps those words; consider editing it by hand.

## Generate once, for hand-written quote questions

In a project set to Suggested, quote questions are written by hand. You can still generate them once from a list that quote questions come from: choose **Generate quote questions…**, pick the forms and collections, choose **Preview changes**, then **Apply**. A passage and form that already has a question is skipped. What is made are ordinary questions, which don't follow later changes to the list.

## Copy or link another project's list

1. Choose **Copy or link a list**.
2. Under **List**, choose a project's list.
3. Under **How**, choose **Copy it** for an independent copy you edit here, or **Link (adopt) it** for one list serving several projects: changes made to it there arrive here.
4. Choose **Copy the list** or **Link the list**.

Passages in books this project doesn't have aren't brought across.

A linked list shows **Linked** and the project it comes from, and you can't edit it here. To make it your own copy, choose **Detach**: later changes to the source list won't arrive.

In a project set to Yes, linking or copying a list can turn up quote questions written by hand. They are listed under "Hand-written quote questions to check": check whether each repeats a generated one, then remove it or change its type.

## Edit lists from the question editor

You can change the lists without leaving the question editor:

1. Select a verse and press ++q++, or choose **Quote List** by the text.
2. The panel **Quote Lists · John 3:16** shows each list, the passages that start at this verse, and how many quote questions come from them.
3. For a list, choose a **Length** (1, 2 or 3 verses from this verse) to add that passage, or choose it again to take it off. ++1++, ++2++ or ++3++ do the same on the first list you can change, and ++esc++ closes the panel.

Linked lists are read only here. When other projects link to a list, the panel says how many change with it. If quote questions are out of date, a line at the top of the text offers **Generate…**. **Open Quote Lists** goes to the full page.

![The Quote Lists panel in the question editor, for a verse on two lists.](../../assets/en/quote-lists-editor-panel.png)

# Question style

A project's question style says what kinds of questions it writes and how: its question types (each with its rule and what counts as a complete answer), its style guide, how verse ranges are written, its match rules and, with a quote list, its quote generation recipes.

Your organization keeps a template of all this. Each new project gets its own copy of the template, which you can adjust for the project or refresh from the organization later.

## Where it is

Open **Settings › Question style**. Organization admins and project managers can change it. Editors read the same page, without changing it, under **Style and lists › Question style** (their menu calls it **Style guide**).

## Change a question type

1. Under **Question types**, click a type's row to open it. Only one type is open at a time.
2. Change what you need (see the list below).
3. Choose **Done** to close it, then **Save**.

To make a new type, choose **Add a type**. To take one out of the project, choose **Delete** on its row, then **Save**. The arrows move a type up or down the list.

![Settings › Question style with one type open in its editor.](../../assets/en/question-style-type.png)

### What a type has

- **Code** and **Name**: the short code editors see on each question, and its full name.
- **Interrogative**: general questions that ask who, what, when, where, why or how.
- **Quote List type**: questions of this type quote or finish a passage on the project's Quote List. They are always word for word.
- **Words from the verse (verbatim)**: the question and answer fill in from the verse text, and editors can't change them without unlocking. Two more options go with it: **Can start mid-verse**, so an editor can click a word to start the passage there, and **Verses covered**, from 1 to 3.
- **Unique scope** and **Unique within this many words**: how soon the question must point to one place in the text (see below).
- **Words in its questions**: **Any words**, or only the verse's words, with questions that use other words belonging to another type you choose. The editor then offers to change such a question to that type.
- **Fixed wording**: the words every question of the type starts with, in the project's language. Write `[reference]` where the reference goes, or build it from `[book]`, `[chapter]` and `[verses]`. For example, "According to [reference]," gives "According to John 3:16,".
- **Rule**: how to write this type. Editors see it, and AI follows it.
- **What counts as a complete answer**: how an answer to a question of this type is judged, written in plain language. Each type has its own, so different types can be judged differently. On a project's Settings > Question style there is one box; the boxes for each language, marked EN and ES, appear only on the organization's Question style. It holds up to 2,000 characters; leave it empty to set none for the type. A change goes through review like the rest of the type, and questions already written stay as they are.
- **Examples**: two or three well-written questions of the type, with their answers. Choose **Add an example** for each. Editors can follow them, and AI drafting uses them.

Each type's share of the questions is set on [Collections & targets](collections-and-targets.md).

### Unique scope

Each type checks that its questions are unique. **Unique within this many words** sets how many words after the question's introduction (its fixed wording, or a prompt before a quotation) it has to become unique. 0 checks nothing. **Unique scope** says unique against what:

- **Project**: a run of words found only once in the project's text.
- **Chapter**: a run of words found only once in its chapter. It may appear elsewhere in the project.
- **Verse**: the question needs to differ only from the other questions of this type on the same verse.

## Verse ranges and match rules

- **Verse ranges**: how `[verses]` writes two or more verses in the fixed wording and quote recipes, for example "16-17, 16-18" or "16 through 17, 16 through 18". A reference such as John 3:16-17 keeps its hyphen.
- **Match rules**: how the apps time and score answers to the project's questions in practice and in matches: answer time, and the points for a correct and a wrong answer. Leave a box empty to use the apps' own. What counts as a complete answer is no longer here: each question type has its own (see above).

## Your changes and the organization

A change you save applies to the project right away. It also goes to the organization's admins for review: the save says how many changes are waiting, and the page shows "changes are waiting for the organization's review" with **Show differences**. Each part that waits carries **For review**.

The admins either accept your change for the organization, so new projects start with it and other projects can take it, or keep it in your project only. Either way, your project keeps using it. Their side is on [Style review](../org-admins/style-review.md).

## Refresh from organization

When the organization's style changed since your project took it, a line beside **Refresh from organization** says what changed and when. To take it:

1. Choose **Refresh from organization**.
2. Choose one:
    - **Update this project's types**: each type your project has takes the organization's version, with the style guide, verse ranges and quote forms. No types are added.
    - **Sync all from the organization**: the same, and the organization's types your project doesn't have are added. The panel names them first.

A refresh replaces your changes still waiting for review with the organization's style; the panel says so before you choose. A type code the organization renamed is renamed in your project too. If nothing differs, the button tells you there is nothing to refresh.

## Quote generation recipes

A project with a quote list has **Quote generation recipes** on the same page. Each passage on a list that gives the project its quote questions becomes up to three questions, one per form: **Quote**, **Finish** and **Finish and give the reference**. For each form:

1. Check it to make questions in that form.
2. Choose the **Type** it becomes, and if passages of several verses should be another type, **Type, several verses**.
3. Change **Wording, one verse** and **Wording, several verses** if you want; left blank, the standard wording shown is used.
4. Check **Answers in quotation marks** if the answers should be quoted.
5. Choose **Save**.

These forms are for your project's language. Like other style changes, a change here waits for the organization's review.

## The style guide

The **Style guide** box holds your rules for writing questions, in plain language. Editors read it, and AI drafting and review follow it. The guide is for the project's language, and the **Style guide** setup step is done once it has text.

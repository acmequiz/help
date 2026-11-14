# Linked projects

A linked book shares its questions with the same book in another project, for example two organizations' John on the same translation. Changes approved in one are suggested to the other, which accepts or rejects them itself. A link is made on **1 Start** with Link; see [Build and Start](build-start.md).

## The two link modes

How changes flow is fixed when the link is made:

- **Master**: changes approved in the source project are suggested here. Changes made here never make work for the source; it can look at them and take one if it wants.
- **Symmetric**: changes approved in either project are suggested to the other. Each one accepts or rejects them in its own review.

On **1 Start**, the **Linked books** card shows each linked book: the project it is linked from, with its mode, or how many projects follow this one in it.

## Outside suggestions

An approved change in a linked project (an **Addition**, an **Edit** or a **Removal**) comes here as an outside suggestion. Suggestions never hold up a milestone or a release, and only the latest one per question is kept.

You hear about them in several places:

- The **Write and review** tab counts them, and **Outside suggestions** at the top of the Overview shows how many wait.
- The strip at the top of the Overview, under **Waiting for you**, offers **Review N outside suggestions**.
- The email digest lists the outside suggestions waiting, and how many are new.
- In the editor, a question with one says **A linked project suggests a change here (edit).** **See it** opens it.

To decide on them:

1. Open **Outside suggestions**. The **Waiting (N)** tab lists each suggestion: where it comes from, what it changes, and the question **Now:**.
2. Choose **Accept** or **Reject** on one. No reason is needed.
3. To decide on several at once, check them (or **All**) and choose **Accept N** or **Reject N**.

Anyone on the project can accept or reject suggestions.

![Outside suggestions: the Waiting tab with an edit from a linked project, and Accept and Reject.](../../assets/en/linked-projects-suggestions.png)

### Changes in following projects

When other projects follow this one in master mode, their changes make no work for you. The **Changes in following projects (N)** tab shows what they changed; choose **Take** on any you want as your own edit.

## Ignore rules

Ignore rules set aside the suggestions you never want to review, such as every edit of one question type. Project managers, organization admins and ACME set them up; nothing is ignored until you do.

1. Open **Outside suggestions** and the **Ignore rules (N)** tab.
2. Under **Ignore suggestions that are…**, choose the **Kind** (or **Any kind**), the **Question type**, and if you like **Question text** with the words it starts with, contains, ends with or matches.
3. Choose **Add rule**.

From then on, matching suggestions go straight to the **Ignored (N)** tab instead of waiting for review. You can still accept or reject them there. **Delete** a rule, and the suggestions it ignored are offered again.

## Detach a book or one question

Detaching ends a link for good. Only ACME can link a detached book again.

To detach a whole book:

1. On **1 Start**, find the book in **Linked books** and choose **Detach**.
2. Read the confirmation and choose **Detach**.

The project keeps its own copy of the questions, and suggestions stop flowing between the two projects. A linked book must be detached before it can be removed from the project's books.

To detach one question, open its details in the editor and choose **Detach this question**. That question becomes this project's own copy; the rest of the book stays linked. An edit of yours waiting on it then waits only for this project's sign-offs. Only project managers, organization admins and ACME can detach.

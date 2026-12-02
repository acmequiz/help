# Releases

The **Release** page is where you plan what quizzers get and when, publish, and tell people. Project managers and organization admins use it; editors see the next release on their Overview.

## Plan milestones

A milestone is a release or a checkpoint. A release sends its chapters to the apps on its date; a checkpoint only measures progress.

1. Under **Milestones**, choose **New milestone**.
2. Under **Kind**, choose **Release** or **Checkpoint**.
3. Choose the **Date**. A release publishes at midnight at the start of this day, in the project manager's time zone, if the project is ready. A checkpoint is Met if its target is reached by the end of the day.
4. Under **Chapters**, choose **All chapters** or a chapter to stop at, such as **Through John 7**.
5. Type a **Target**: the questions needed in these chapters. Leave it empty for the default, the project target shared out by verses.
6. Choose **Save**.

A project can have several releases, each with more chapters (through John 7 in December, then all chapters in March, for example), and checkpoints anywhere between them. The first release must be due on or before the project's Available from date, and every milestone on or before its Archive on date.

The table shows each milestone's **Date**, **Kind**, **Chapters**, **Target**, **Progress** and **State**: **Next release**, **Next checkpoint**, **Upcoming**, **Late**, **Release 2**, **Met** or **Missed**. A date that was moved shows how many times. **Edit** and **Delete** are on each row that hasn't been released or settled.

## Publish a release

The strip at the top shows the **Next release**: how many days are left, its target, and how many questions are approved.

When the project is ready, the strip says how many questions go out. When it isn't, it lists what is missing, each item a link to where you fix it: edits waiting for sign-off, approved questions with no collection, questions with no category, a target not met, generated quote questions out of date with the Quote Lists, no release planned, or the project still in Setup.

1. Choose **Publish Project**.
2. **Publish now?** shows the release number, its chapters and how many questions go out: approved questions will be immediately available in the apps, instead of on the milestone's date.
3. Choose **Publish Project**.

![The Release page: the next release with its progress and what still stops it from publishing, and the milestone plan below it.](../../assets/en/releases-publish.png)

If nothing changed since the last release, the milestone is marked done and no new release is made.

## On a milestone's date

You don't have to publish by hand. A release whose date has come publishes itself just after midnight in the project manager's time zone, if the project is ready.

If it isn't ready, the milestone turns **Late** and a banner says so. The editor keeps checking every hour and publishes as soon as the project is ready; you can also move the date, or lower the target and publish. From 14 days before a release that isn't ready, a banner and a line in your email digest warn you.

## The lock after the last release

When a release goes out and no other release is planned, the project locks (**Locked**): its questions can't be changed until another release is planned. Comments, chat and the milestone plan stay open. A checkpoint doesn't unlock the project; only a planned release does. Deleting the last planned release warns you that the project will lock.

## What each release changed

Under **Published**, each release shows how many questions were added, changed and removed, how many Quote Lists changed, and how many jump marks (») were updated. **Show changes** lists them: **Added**, **Changed** with **Before** and **After** side by side, and **Removed**. To print a release's changes, export a Change list (see [Export](export.md)).

## Changes waiting

Once the project is published, **Changes waiting** lists the approved changes in the next milestone's chapters, which go out with it. The editor also brings each question's jump mark (») up to date where the questions or the text changed, and shows the count, such as **Jump marks updated: 14**, so the next release carries them.

## Releasing restricted collections

Collections that are **Restricted until a date** are listed under **Releasing restricted collections**, with their date. Each one is released on its date, at midnight in the project manager's time zone. To change the date, pick a new one and choose **Move date**; to release it sooner, choose **Release now**. A collection waits for the project's first publish (**Waits for the first publish**), and once released it shows **Released Oct 12, 2026**. Which collections are restricted is chosen on [Collections and targets](collections-and-targets.md).

## Tell people: the notify list

The **Notify list** holds people to tell when the project is released.

1. Under **Add people**, type or paste one or more addresses, separated by commas, spaces or lines, and choose **Add**.
2. Each new address first gets an email asking them to confirm. Until they do, it shows **Waiting for confirmation** and gets nothing else; an address nobody confirms leaves the list after 30 days.

You can add at most 100 new addresses a day to one project. An address that unsubscribed can't be added again. **Delete** takes a confirmed address off.

Nothing is sent to the list automatically. To write to it:

1. Choose **Email the notify list**, or after a release **Tell your notify list**, which starts a ready-made email about it.
2. Fill in the **Subject** and **Message** (plain text) and choose **Send to 42 people**.

Replies come to you, and each email ends with a line saying why the person got it and an unsubscribe link. **Sent** lists the emails you sent.

![The Notify list with confirmed and waiting addresses, and Tell your notify list.](../../assets/en/releases-notify.png)

## The "it went out" email

After each release, the project's managers get an email saying that release went out, on its date or when you published it, with a reminder and a link to tell the notify list.

## The morning email's time

When chapters are left without an editor (an invitation withdrawn or expired before anyone accepted it), the project's managers get one email about them in the morning. To choose when it comes, open **Project settings › General**, set the **Morning email**'s **Time** and **Time zone** (7:00 Eastern Time to start), and choose **Save**.

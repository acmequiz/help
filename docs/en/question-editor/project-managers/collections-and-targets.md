# Collections and targets

Collections group a project's questions by how they are used. Targets say how many questions are enough. Both are on **Project settings › Collections & targets**.

Project managers and organization admins change this tab. Editors see the same tab, read only, in the sidebar, as **Collections & targets**. Change what you need, then choose **Save** at the foot of the page. While the project is locked after its last release, the tab waits until another release is planned (see [Releases](releases.md)).

## Set the project target

Under **Targets**:

1. Under **Project target**, choose how you count: **Total questions** (5,000 to start), spread evenly over the verses, or **Per verse**, with **Questions per verse**. The box shows what the other number comes to, for example "About 6 per verse over 830 verses".
2. Set the **"Over" marker**: a verse shows ▲ once its questions reach its target plus this number.

Approved questions and new ones waiting for sign-off count toward the verse they reference. Removed questions and quote questions don't count. Every change is logged, and the counts across the project recalculate at once.

Each milestone can also have its own target for its chapters. You set it with the milestone on the Release page; left empty, it is the project target shared out by verses. Progress against the targets is on the Overview (see [Progress](progress.md)).

## Set a share for each question type

Under **Question types**, you can give each type a percent of the project's questions. A total of 100% is clearest; the shares are taken relative to each other. Quote types aren't listed, because quote questions don't count. When the organization's style suggests a share, it shows under the box.

AI drafting and the suggested type aim for these shares. A type that is short shows as a hint, never as a verse color.

**Type selected for new questions** picks the type a new question starts with, or **None**.

## Collections

Every question is in exactly one collection, named for how its questions are used: Study, Practice, Local, District, Official or Tournament, for example.

1. Under **Collections**, choose **Add a collection** and type its **Name**.
2. Pick a **Color**, or leave it on **Auto**. The arrows move a collection up or down the list.
3. Choose its **Availability** (see below).
4. To give collections a minimum, choose **Collection minimums as**: **Number of questions** or **Percent of the project target**. Then fill in **Minimum count** or **Minimum (% of target)** for each one.
5. Under **Collection for new questions**, pick where new questions go. Editors can change it on each question.

![The Collections card with three collections, their availability and minimums, and Collection for new questions.](../../assets/en/collections-and-targets-collections.png)

With no collection for new questions, new questions stay **Unassigned**. Unassigned questions are never served to the apps, and approved questions with no collection keep the project from being published.

**Delete** takes a collection off the list when you save. Its questions become Unassigned.

## Open and restricted collections

Each collection's **Availability** is one of:

- **Open**: its questions go to the apps with each release.
- **Restricted**: its questions never go to the apps. They go only to the tournament directors you give access to (see below).
- **Restricted until a date**: restricted until the date under **Until**, then released.

A collection restricted until a date is released on that date, at midnight in the project manager's time zone, or sooner with **Release now** on the Release page. It is never released before the project's first publish, and its release goes ahead even while the project is locked. Releasing it and moving its date are on the Release page; see [Releases](releases.md).

## Tournament access

The **Tournament access** card gives tournament directors the released questions of restricted collections, by email, until an end date. Project managers and organization admins see it; editors don't. Directors download a question list or an Excel file with their name in the footer (see [Tournament sets](../tournament-directors/tournament-sets.md)). Files already downloaded can't be called back.

### Give one person access

1. Choose **Give access**. The button shows once the project has a restricted collection saved.
2. Pick the **Collections** (restricted ones only), type the **Email** and choose the **Last day**: at the latest, the project's Archive on date.
3. Add a **Note** if you like, one line such as a district's name.
4. Choose **Give access**. The director gets an email with a link to their tournament sets.

An address has one access per project: to give it more, change its date or revoke it first.

![The Tournament access card with two directors, their status and downloads, and one access code.](../../assets/en/collections-and-targets-access.png)

### Statuses

- **Waiting for first sign-in**: the director hasn't signed in yet.
- **Active**: they have signed in, and the set is on their Tournament sets page.
- **Ended**: the last day has passed.
- **Revoked**: you or another manager revoked it; who and when shows under the status.
- **Lapsed**: someone claimed a code but didn't sign in within 7 days. Give access again if they still need it.

**Downloads** shows how many times the set was downloaded, and when last.

### Change, send again or revoke

Open the menu at the end of the row:

- **Change date** moves the last day, never after the project's Archive on date.
- **Send again** emails the director again, up to 3 times a day.
- **Revoke** ends the access at once: the set leaves their Tournament sets page.

Archiving the project ends every access.

If a director deletes their account, access they never signed in with is removed from the list. Access they used shows **Revoked**, with "Account deleted" and the date under it. Their address stays only where they downloaded a set, as your record of who holds those files, until the project is deleted.

### Access codes

One code can serve several directors. Under **Access codes**:

1. Choose **Make a code**.
2. Pick the **Collections**, the number of **People** (1 to 200), the **Last day** and an optional **Note**, and choose **Make a code**.
3. **Your access code** shows the code. This is the only time it is shown: choose **Copy code**, then **Done**.
4. Give the code to the directors with the address the dialog shows. Each one enters it with their email and gets an email to sign in.

Each code's row shows how many places are taken, such as **3 of 20 used**, and its status: **Active**, **Used up**, **Ended** or **Revoked**. A claim not signed in within 7 days lapses and frees its place. Each person who claims a code appears in the list above, with **With code …4F2K** under their name.

**Revoke** stops anyone from using the code from now on. Access already given with it stays: revoke each one on its own.

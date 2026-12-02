# Quiz formats

A quiz format says what one quiz is made of: its sections, how many questions of each type go in them, and where some types go. Coaches pick a format when they make sets, and the default is picked first. Your organization keeps its formats on **Organization › Quiz formats**.

Organization admins and ACME add, change and delete formats. A project manager who follows the organization's link from a project sees the same tab, read only (see [If you can't change formats](#if-you-cant-change-formats)). Changes reach the apps at their next sync.

## See your formats

Each format is one row: its name, **Default** on the one coaches get first, and a summary line (for example, "20 questions · 4 rules · last question P"). The default is always first. A row has these buttons:

- **Set as default** makes it the format coaches get first. The old default becomes an ordinary format.
- The arrows at the left of a row (**Move up** and **Move down**) change the order of the formats after the default. The default stays first.
- **Delete** asks in the row: **Delete** again to confirm, or **Cancel**. Coaches lose the format at their next sync; sets they already printed stay as they are. The default's **Delete** is off while other formats exist: set another one as the default first.

An organization can have up to 10 formats. At the bottom, "3 of 10 formats" counts them, and **Add format** is off at 10. With none, the tab says **No quiz formats yet**. Coaches need at least one to make sets.

![The Quiz formats tab with three formats: the default first, and the buttons in each row.](../../assets/en/quiz-formats-list.png)

## Add a format

1. Choose **Add format**. A new format opens in place, as a copy of the default (named like "Quiz of 20 (copy)"). The first format an organization adds starts with one section of 20 questions and no rules.
2. Give it a **Name**.
3. Set up its sections (see [A section](#a-section)).
4. Choose **Save** in the bar at the bottom of the page. **Save** is off until the format is whole; the bar says what is missing.

A new format stays open after you save it. Choose **Close** to go back to the list.

## Change a format

Choose its row to open it in place. Change what you need and choose **Save**. To leave without saving, choose **Close**: when something changed, you are asked **Close without saving?** Choose **Keep editing** to go back, or **Discard changes**.

Only one format is open at a time. If someone else saved a format while you had it open, **Save** says so; close it and open it again.

![A format open in place: its name, the section with its rules, the placement and the numbers as they print.](../../assets/en/quiz-formats-open.png)

## A section {#a-section}

A format has one to four sections (**Add section**; four is the most). Each section has:

- **Prints as**: **Questions**, **Toss-ups** or **Bonus Questions**.
- **Number of questions**: **A number**, or, in a later section, **Percent of Section 1** (or of another earlier section). The line at the top of the section reads, for example, "Questions · 20".
- **Order**: **Mixed, as the coach chooses**, or **In the order of the rules**, which prints the types in the order of the rules below.

A section after the first has **Delete** at its top right.

### How many of each type

**How many of each type** is a table of rules. Each rule says which types it covers and how many of the questions they make:

- **Types**: choose **Pick types** to open the list of your organization's types (and its categories, when it has them), check the ones the rule covers, and choose **Done**. **From the memory verse list** narrows the rule to memory questions (**Memory questions**, **Not memory**, **Quote memory**, **Finish memory** or **Finish with reference**).
- **How many**: **Exactly** a count, **Between** a minimum and a maximum, a **Percent** of the section (the box shows what that comes to, for example "% = 2"), or **The rest**, which takes what the other rules leave. Only one rule in a section can take the rest.
- **Shared between them**: shown when a rule covers more than one type. **As available** takes whatever the coach has; **Evenly** spreads the questions between the types.

Choose **Add rule** for another one, **Delete** to remove one, and the arrows at its left to move it.

Under the table, a line adds the rules up: for example, "The rules ask for at least 13; “The rest” takes what’s left of the 20." In a section whose only rule is **The rest**, the line reads "“The rest” takes what’s left of the section’s 20 questions."

A rule that names a type the organization no longer has shows a note in its row. It says the type is no longer one of the organization's types and what coaches will see: "This edition has no P questions." Delete the rule or pick another type.

### Placement

**Placement** keeps a type in certain places. With none, it reads "None: every position is mixed." Choose **Add placement**, pick the types, then **Where**:

- **At positions**: type the question numbers, separated by commas (for example 4, 8, 12).
- **Between positions**: **From** one number **to** another, counted from **The start** or **The end** (**Counted from**).
- **The last question**: the type is always the last question of the section.

A placement that names a type the organization no longer has shows the same note: the type is no longer one of the organization's types, and coaches see "This edition has no P questions." Change or delete its placement.

### Printing and scoring

The summary beside **Printing and scoring** tells how the section prints (for example, "Numbered 1 to 20 · Always printed · No points"). Choose **Change** to set it, and **Hide** to fold it away:

- **Prints** (from the second section on): **After section 1**, or **On its own sheet**.
- **Numbers** (from the second section on): **Start at 1**, or **Continue from section 1**.
- **Mark**: **Numbers only**, or a star (the choices read "\* in place of the number" and "\* before the number"). With a star, **From question** says where it starts.
- **Coach may leave it out**: **No, always printed**, **Yes, in at the start** or **Yes, out at the start**.
- **Points per question**: a number, or empty for no points.

At the bottom of the section, **Prints as** shows the question numbers as they print. A type kept in a place shows its code under its number, and **Placement** between positions adds "Kept between positions 6 and 10".

## When a format can't be saved

A format with a problem can't be saved. The problem is told in words under the section it belongs to, and the bar at the bottom names the first one next to **Save**: a rule needs a type, the minimums add up to more than the section's questions, a position is past the last question, the name is already taken, and so on. Fix it and **Save** turns on.

![A format with a problem: the section says the minimums add up to more than its questions, and the bar at the bottom names it.](../../assets/en/quiz-formats-problem.png)

## If you can't change formats {#if-you-cant-change-formats}

If you can open the organization page but don't administer the organization, you see the formats and their sections, and can open a format to read it, but nothing changes: there is no **Add format**, no arrows and no **Delete**. The tab says the formats are set by the organization's admins.

![The Quiz formats tab as a project manager sees it: the formats, with no buttons.](../../assets/en/quiz-formats-read-only.png)

## On a phone

The tab works on a phone, except that the arrows that change the order of the formats are hidden. Change the order on a computer.

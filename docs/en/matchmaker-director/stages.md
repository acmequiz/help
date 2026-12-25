# Stages

Stages is where you say how each division plays its day. A division plays its stages in order: for example a round robin, then an elimination of the top teams. Here you build the stages, choose who plays in each, and see what a change would do before you keep it. The matches themselves are made on [Schedule](schedule.md).

## What you can do here {#what}

- See every stage of the event in one table, and set the defaults a new stage starts from.
- Add and rename divisions, pick the rooms each one plays in, and place the teams.
- Make the stages of a division from a ready chain, or one at a time.
- Choose where a stage's teams come from, how they are grouped and what kind of play it is.
- Pick the quiz format a stage's question sets follow.
- Choose how a stage starts its scores, and whether it counts toward the event average.
- Group teams by hand, set the afternoon tiers, and set a stage's ranking.
- Scatter quizzers into new teams for one stage.
- Re-plan the unplayed matches when the seeds change.

## The stages of this event {#overview}

The top of the screen lists every stage of the event in the table **Stages of this event**, one row per stage. Each stage has its own divisions: teams placed by hand, or flowing from an earlier stage's standings. The columns are **Stage**, **Type settings**, **Rules**, **Divisions and teams** and **State**. Press a row to pick its stage: its divisions show under the table, and the chain further down picks the same stage.

!!! screenshot "director-stages-overview"
    The top of the Stages screen: the Stage defaults bar, the table of stages, and the divisions of the picked stage.

When a stage was changed after its matches were made, a band under the table says what changed since Generate, with a button to generate its matches again.

## Stage defaults {#defaults}

The bar **Stage defaults** says what a new stage starts with: its **Rules**, its **Questions** and its **Spares**. A stage you already made keeps its own until you change it. Press **Change** to open the window **Stage defaults**:

- **Rules for a new stage** is either each division's rules, or one of the event's rules for every new stage.
- **Questions for a new stage** is **Same set for each round** or **A different set for each match**.

Under them, **Tournament defaults** holds the choices a new stage starts from. A stage can still change any of them for itself. Each row shows its value and where it comes from: the rules, or this event.

- **Seed by** is what a stage's teams are ranked by when they come from an earlier stage: the win and loss record, the average, or the placement points.
- **What a win is** says what counts as a win in a match of three or four teams: a first place only, or every team a team finishes ahead of.
- **Out after** is how many losses put a team out of an elimination stage.
- **Series to** is how many wins end a series.

A row you change shows that it was changed for this event, with a button “Use the rules’ value” to bring it back. Press **Save** to keep your choices, or “Cancel” to change nothing. If some stages are not generated yet and hold the old value, Director lists them and asks whether to change them too: check “Also change these stages” to do so. A stage that has matches always keeps its own values, and a change here never reseeds it.

!!! screenshot "director-stages-defaults"
    The Stage defaults window, with the rules and questions for a new stage, the Tournament defaults rows, and the tile Where these go.

The tile **Where these go** explains who is touched by a change: **New stages** start with the values, **Stages not generated yet** are asked first, **Generated stages** keep their own values, and **The rules** stay as they are.

## Divisions {#divisions}

A division is a set of teams that quiz against each other, such as Experienced and Novice. Under the table, a tile lists the divisions of the picked stage, such as “Divisions in Round robin”. Each row has the **Division**, its **Teams**, its **Question sets** and its **Rooms**.

- Press **Add division** under the rows to add a division to the stage: type the name of the new division, then press “Add”.
- Press **Rename** on a row to give the division a new name, then press **Save name**.
- Press the division's **Rooms** to pick the rooms it plays in. A room can be shared with another division. Press **Save** to keep the rooms. A division with no room says “No rooms”. Add the rooms themselves on [Event details](setup.md#details).
- Press **Place teams** to put each team of the stage in a division, or leave it out of the stage with “Left out”. “Same as an earlier event” places every team that played there the same way. Press **Save** to keep the places.
- Once every team is placed, press **Generate matches** (or **Generate bracket** for an elimination) to make the stage's matches.

!!! screenshot "director-stages-divisions"
    The divisions of a stage, each with its teams, question sets and rooms, and the window that picks a division's rooms.

A team belongs to one division of a stage. A stage that takes its teams from an earlier stage keeps each division flowing into its own division; pick placed by hand in the stage form to mix them or to add teams.

When the event has no division yet, the screen says so and offers **Add division**. For a division with no stage, press **New division** beside the division buttons of the chain. A division that has no stage can be deleted from the chain; a division that still holds teams is kept, and Director says why.

### Room groups from before {#old-groups}

Room groups are no longer made: each division of a stage picks its own rooms. An event that was set up with room groups lists them under **Room groups from before**, each **Room group** with its **Rooms**. They are kept to read and cannot be changed.

## The chain of stages {#chain}

The tile **Stages** shows the chain of the division you picked. The buttons under **Division** switch between divisions; each says how many stages it has, or “no stages”. A card for each stage shows its number, its name and its matches, with an arrow to the next one. Press a card to pick that stage.

!!! screenshot "director-stages-chain"
    The Stages screen with the Stages tile: the division buttons and the chain of two stages.

A division with no stages says so, and offers **Start from a Quickstart** and **Add a stage by hand**. A division can have no stage until its teams are known; if the event has no division yet, add one first: see [Divisions](#divisions).

## Quickstart {#quickstart}

Press **Quickstart** to make a whole chain at once. The window takes a **Chain**, the **First chain** and, for a chain that ends in an elimination, what **Elimination takes** (the top 4 or the top 8), what a team is **Out after** and the **Quizzers in the last match**. Under **What this gives the division**, a preview says what the division gets. If too few teams are checked in, it says so, and you can apply now and generate later. Press **Make the stages** to make them, or **Cancel** to change nothing. You can change any stage afterward like one built by hand.

!!! screenshot "director-stages-quickstart"
    The Quickstart window with a chain picked and the preview of what the division gets.

## Add or change a stage {#form}

Press **Add a stage** to add one, or pick a stage and press **Change this stage**. A form opens with the tile **Check** beside it, which runs as you change anything and says “This stage can be saved.” or why not. Press **Save** on the bar at the foot to keep the stage, or **Discard changes** to drop it.

!!! screenshot "director-stages-form"
    The stage form with its four groups of fields, and the Check and What saving does tiles beside it.

### Where the teams come from {#from}

The group **Where the teams come from** takes the stage's **Name** and **From**: the teams checked in, the top N of an earlier stage, all of an earlier stage, or teams chosen by hand. For an earlier stage, pick the **Earlier stage**, and **Seed by** how the teams are ranked. **How many** gives the number for a top N. For teams chosen by hand, check the teams in the list.

### How they play {#how}

The group **How they play** takes the **Grouping**: one pool, three groups by seed, a snake into groups, or groups made by hand. Then the **Kind** of play:

- Round robin: every team meets every other.
- Round robin with a number of matches a team.
- Elimination, with **Out after** how many losses. When three or four teams play a match, **Who takes a loss** is the last place only, or everyone but the winner.
- A top-N individual match, with its **Form**: **One room** or a round robin on balanced teams.
- A series to a number of wins (**Wins needed**).
- Matches made by hand.

**Teams a match** says how many teams meet at once, and **Question sets** says whether a round or a match gets a set. **Quiz format** says which of your organization's formats those sets follow: see [A stage's quiz format](#quiz-format). A hint under a choice says whether it is the usual one for these rules or has been changed for this stage.

### Scores {#scores}

The group **Scores** says how the stage starts. **Scores carried over** takes a stage's standings from an earlier stage, or none. **Starting score** is 0, part of an earlier average (then **How much** and **Of the average in**), or a formula, in the NextGEN equation language: press **Check the formula** to test it. **Counts toward the event average** is Yes or No. A match counts only the points earned in it, so a starting score can decide the match but never goes into the average.

### Rooms {#rooms}

The group **Rooms** no longer picks rooms: a division's rooms are picked in its row at the top of the screen (see [Divisions](#divisions)). A new stage uses its division's rules, and a stage keeps its rules.

### What saving does {#effect}

The tile **What saving does** says what happens when you press Save: a new stage is added after the last one; a change that touches matches says how many are cleared and that the schedule's revision goes up by one. A new quiz format for a stage that has question sets says that those sets stay as they were made. **In plain words** gives the stage's rules in short sentences while you edit.

## A stage's quiz format {#quiz-format}

A quiz format says what a question set is made of: its sections, and how many questions of each type go in them. Your organization sets its formats in the Question Editor, and they come to the event with the questions granted to it. The format belongs to the stage, and all of the stage's divisions share it.

To change it:

1. Pick the stage and press **Change this stage**.
2. In the group **How they play**, pick the format under **Quiz format**. If the event has no formats yet, the list is not there: press **Sync** on [Question sets](sets.md#tabs) first.
3. Read **What saving does**, then press **Save**.

The command **Pick a stage's quiz format** on ++ctrl+k++ does the same without opening the form.

### The default format {#format-default}

Your organization's default format comes first in the list, with “(default)” after its name. A stage follows it until you pick another. If your organization makes another format its default, the stages on the default follow the new one after the next sync. If no format is the default, the list starts at “No format picked yet”: pick one before you make the stage's sets.

### Sets made and matches played {#format-sets}

You can change the format until the event is closed, even after matches have been played. The sets the stage has stay as they were made, so played matches and their scores do not change. Sets you make from then on follow the new format. To move a set that no match has started from to the new format, [remake it](sets.md#sets).

If the list shows the stage's pick as “A format no longer synced”, this event no longer holds that format. Pick another one before you make more sets.

## One stage {#stage}

Pick a stage to see it. Its tile has the buttons **Scatter quizzers** (for a round robin, a part round robin or a top-N), **Read in plain words**, **Change this stage** and **Remove stage**, and a list of its parts: **Who plays**, **Grouping**, **Kind**, **Teams a match**, **Question sets**, **Quiz format**, **Rules**, **Rooms**, **Ranking**, and **When it's made**.

!!! screenshot "director-stages-stage"
    The tile of one stage with its buttons and the list of its parts, and the Matches tile beside it.

Under it, the tile **Matches** says how many matches the stage has, and its **Starting score**. Under “Starts at”, a table gives each team's starting score and where it comes from: carried over, from a formula or from the average.

When the stage has matches that have started or been played, a gold line says so, and its groups, its quizzers and its scores can no longer change.

### Remove a stage {#remove}

Press **Remove stage**. Director asks, and says how many matches go with it; none may have been played. Press **Remove the stage** to remove it, or “Keep it” to change nothing.

## Groups {#groups}

The tile **Groups** shows how the teams of the stage are divided: a count of groups, and the teams of each. For each team, **Move to…** puts it in another group, or in a new one. A hand move makes the stage's groups “made by hand”. Generate on Schedule waits until every team is in a group. When the stage has started, the groups cannot change.

!!! screenshot "director-stages-groups"
    The Groups tile with two groups and the Move to control on each team.

## Afternoon tiers {#tiers}

For a round robin of one pool or three groups by seed, the tile **Afternoon tiers** can split the teams into tiers by seed. Choose **Tiers** next to **Grouping**, and Director proposes the fewest tiers, 2 or more, that end by the finish time. “Use the proposal” takes it; **How many tiers** and the sizes, top first, change it by hand, with “One tier fewer” and “One tier more”. A line says whether the day ends in time. Press **Save the tiers** to keep them, or **Discard changes**.

The tile **Seeds and cut lines** lists the teams by seed with a cut line between tiers. Drag a cut line, or press its arrows, to move the cut by one seed.

!!! screenshot "director-stages-tiers"
    The Afternoon tiers tile with a proposal of two tiers, and the Seeds and cut lines tile beside it.

## Ranking {#ranking}

The tile **Ranking** lists the criteria that put the teams in order, the first one first. **Up**, **Down** and **Take out** change the list; **Add a criterion** and **Add** put one in. The director's decision is always last: a tie left after the list goes to you. **Save ranking** keeps it, and “Use the rules' order” goes back to the rules. A ranking change moves no match, so the schedule's revision stays as it is.

## Scatter quizzers {#scatter}

Scatter quizzers makes new teams for one stage only, from the quizzers of the stage's teams; each quizzer's own team stays the same for every other stage. Press **Scatter quizzers** on a stage. The window asks **How to place them**: **Balanced**, **Brackets**, **Random**, **First letter of first name** or **Last initial**. **Team size** and **Matches a team** change the shape, and **Counts toward the event average** says whether the stage counts. Under “New teams”, a table shows each team with its quizzers and their averages; teammates on one new team are marked in gold. Press “Move” to move a quizzer by hand. Nothing changes until you press an apply button; **Cancel** drops it.

For a top-N stage, the button reads “Place the top” and a number: it places the best quizzers by average, evenly or at random.

!!! screenshot "director-stages-scatter"
    The Scatter quizzers window with the balanced teams and a quizzer being moved.

## When the seeds change {#drift}

When an earlier stage's standings change after a later stage was seeded, a line on the later stage says the seeds are out of date. Press “Re-plan the unplayed matches” to see what would change, then “Apply the re-plan”, or “Back”. Press “Keep the seeds” to leave them as they are. Matches already played or running stay as they are.

## Keys {#keys}

- ++tab++ moves between the tiles, the fields and the buttons, and ++enter++ presses a button.
- ++esc++ closes a window and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Event setup and Event details](setup.md)
- [Schedule](schedule.md)
- [Teams and quizzers](teams.md)
- [Rules](rules.md)

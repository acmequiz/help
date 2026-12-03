# Stages

Stages is where you say how each division plays its day. A division plays its stages in order: for example a round robin, then an elimination of the top teams. Here you build the stages, choose who plays in each, and see what a change would do before you keep it. The matches themselves are made on [Schedule](schedule.md).

## What you can do here {#what}

- Make the stages of a division from a ready chain, or one at a time.
- Choose where a stage's teams come from, how they are grouped and what kind of play it is.
- Choose how a stage starts its scores, and whether it counts toward the event average.
- Group teams by hand, set the afternoon tiers, and set a stage's ranking.
- Scatter quizzers into new teams for one stage.
- Re-plan the unplayed matches when the seeds change.

## The chain of stages {#chain}

The tile **Stages** shows the chain of the division you picked. The buttons under **Division** switch between divisions; each says how many stages it has, or “no stages”. A card for each stage shows its number, its name and its matches, with an arrow to the next one. Press a card to pick that stage.

!!! screenshot "director-stages-chain"
    The Stages screen with the Stages tile: the division buttons and the chain of two stages.

A division with no stages says so, and offers **Start from a Quickstart** and **Add a stage by hand**. A division can have no stage until its teams are known; if the event has no division yet, add one on [Event setup](setup.md#divisions) first.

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

**Teams a match** says how many teams meet at once, and **Question sets** says whether a round or a match gets a set. A hint under a choice says whether it is the usual one for these rules or has been changed for this stage.

### Scores {#scores}

The group **Scores** says how the stage starts. **Scores carried over** takes a stage's standings from an earlier stage, or none. **Starting score** is 0, part of an earlier average (then **How much** and **Of the average in**), or a formula, in the NextGEN equation language: press **Check the formula** to test it. **Counts toward the event average** is Yes or No. A match counts only the points earned in it, so a starting score can decide the match but never goes into the average.

### Rooms {#rooms}

The group **Rooms** takes the **Room group** the stage plays in. The default is the division's own group. A new stage uses its division's rules, and a stage keeps its rules.

### What saving does {#effect}

The tile **What saving does** says what happens when you press Save: a new stage is added after the last one; a change that touches matches says how many are cleared and that the schedule's revision goes up by one. **In plain words** gives the stage's rules in short sentences while you edit.

## One stage {#stage}

Pick a stage to see it. Its tile has the buttons **Scatter quizzers** (for a round robin, a part round robin or a top-N), **Read in plain words**, **Change this stage** and **Remove stage**, and a list of its parts: **Who plays**, **Grouping**, **Kind**, **Teams a match**, **Question sets**, **Rules**, **Rooms**, **Ranking**, and **When it's made**.

!!! screenshot "director-stages-stage"
    The tile of one stage with its buttons and the list of its parts, and the Matches tile beside it.

Under it, the tile **Matches** says how many matches the stage has, and its **Starting score**. Under **Starts at**, a table gives each team's starting score and where it comes from: carried over, from a formula or from the average.

When the stage has matches that have started or been played, a gold line says so, and its groups, its quizzers and its scores can no longer change.

### Remove a stage {#remove}

Press **Remove stage**. Director asks, and says how many matches go with it; none may have been played. Press **Remove the stage** to remove it, or “Keep it” to change nothing.

## Groups {#groups}

The tile **Groups** shows how the teams of the stage are divided: a count of groups, and the teams of each. For each team, **Move to…** puts it in another group, or in a new one. A hand move makes the stage's groups “made by hand”. Generate on Schedule waits until every team is in a group. When the stage has started, the groups cannot change.

!!! screenshot "director-stages-groups"
    The Groups tile with two groups and the Move to control on each team.

## Afternoon tiers {#tiers}

For a round robin of one pool or three groups by seed, the tile **Afternoon tiers** can split the teams into tiers by seed. Choose **Tiers** next to **Grouping**, and Director proposes the fewest tiers, 2 or more, that end by the finish time. **Use the proposal** takes it; **How many tiers** and **Sizes, top first** change it by hand, with “One tier fewer” and “One tier more”. A line says whether the day ends in time. Press **Save the tiers** to keep them, or **Discard changes**.

The tile **Seeds and cut lines** lists the teams by seed with a cut line between tiers. Drag a cut line, or press its arrows, to move the cut by one seed.

!!! screenshot "director-stages-tiers"
    The Afternoon tiers tile with a proposal of two tiers, and the Seeds and cut lines tile beside it.

## Ranking {#ranking}

The tile **Ranking** lists the criteria that put the teams in order, the first one first. **Up**, **Down** and **Take out** change the list; **Add a criterion** and **Add** put one in. The director's decision is always last: a tie left after the list goes to you. **Save ranking** keeps it, and “Use the rules' order” goes back to the rules. A ranking change moves no match, so the schedule's revision stays as it is.

## Scatter quizzers {#scatter}

Scatter quizzers makes new teams for one stage only, from the quizzers of the stage's teams; each quizzer's own team stays the same for every other stage. Press **Scatter quizzers** on a stage. The window asks **How to place them**: **Balanced**, **Brackets**, **Random**, **First letter of first name** or **Last initial**. **Team size** and **Matches a team** change the shape, and **Counts toward the event average** says whether the stage counts. Under **New teams**, a table shows each team with its quizzers and their averages; teammates on one new team are marked in gold. Press **Move** to move a quizzer by hand. Nothing changes until you press an **Apply** button; **Cancel** drops it.

For a top-N stage, the button reads “Place the top” and a number: it places the best quizzers by average, **Even** or **Random**.

!!! screenshot "director-stages-scatter"
    The Scatter quizzers window with the balanced teams and a quizzer being moved.

## When the seeds change {#drift}

When an earlier stage's standings change after a later stage was seeded, a line on the later stage says the seeds are out of date. Press **Re-plan the unplayed matches** to see what would change, then **Apply the re-plan**, or **Back**. Press **Keep the seeds** to leave them as they are. Matches already played or running stay as they are.

## Keys {#keys}

- ++tab++ moves between the tiles, the fields and the buttons, and ++enter++ presses a button.
- ++esc++ closes a window and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Event setup](setup.md)
- [Schedule](schedule.md)
- [Teams and quizzers](teams.md)
- [Rules](rules.md)

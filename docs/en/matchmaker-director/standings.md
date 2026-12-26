# Standings

Standings shows how the teams and the quizzers rank on one stage. It counts a match the moment its result arrives, shows every tie, lets you decide a tie you must break, and shows the order the ranking uses. The ranking itself belongs to the stage: you set it on Stages, and here you can look at it, preview a change and keep it.

## What you can do here {#what}

- See the teams of a stage in their places, with their points, average, errors and wins.
- See the quizzers of a stage in their places.
- Watch a match as it is played, with the Live switch.
- Break a tie the ranking cannot separate, and change that pick later.
- Preview a different ranking, and keep it only if you like it.
- Read a room's result file that did not come over the network.
- Open the record of any match that counted, and the protests.
- Print the standings of a stage, on [Print and export](printing.md).

## The table {#table}

Standings opens on the stage in front. The line under the title says which division and stage you are looking at, how many matches have counted, and where the cut line is. When the event has more than one division, a row of division buttons comes first. A second row has one button for each stage of the division; choose a stage to see its standings. The group **Show** is a pair of buttons: **Teams** and **Quizzers**.

!!! screenshot "director-standings-teams"
    Standings for a stage: the title and its line, the division and stage buttons, the Teams table with its columns, and the Matches counted tile below.

The Teams table has one row for each team, with these columns: **Place**, **Team**, **Played**, **Points**, **Average**, **Errors** and **Wins**. A last column, **Note**, says what Director has to say about the row, such as that the team forfeited, that it is tied, or that it is the last place into the next stage. “Fouls” shows only when the stage ranks by fouls, and “Placement points” only when the stage ranks by them or a later stage seeds by them. Click a heading to sort by it. **Place** is always the ranking's place, whatever you sort by; the line above the table says how the table is sorted.

When a stage takes only the first places into a next stage, a line under the last team that goes on marks the cut. The cut shows when the table is sorted by Place.

Results count the moment they arrive, and a correction changes the standings at once. A team that played fewer matches than the others is compared per match, and the page says so.

## Quizzers {#quizzers}

Choose **Quizzers** to see the quizzer table of the same stage. Its columns are **Place**, **Quizzer**, **Team**, **Matches**, **Points**, **Average points** and **Errors**. Type a name in **Find a quizzer** to narrow the list; if nobody matches, the screen says so and offers to show all of them again.

!!! screenshot "director-standings-quizzers"
    The Quizzers table with the Find a quizzer box and its column headings.

## Live {#live}

The switch **Live** shows the running points of the matches that are being played right now, in a Live column next to the team's own points. The table itself counts a match only when its result arrives, and live points are never printed, exported or published. A line above the table names the matches that are being played.

## Ties {#ties}

When the ranking cannot separate teams, a band over the table names the tie. At the last place into a next stage the band is gold, because the stage cannot start until you decide. The band has a button, **Break the tie**, that opens a window headed “Break a tie” with the place and the stage. When the rules settle a tie with a quiz-off, the button says so, and you enter the order the quiz-off ended in.

!!! screenshot "director-standings-tie"
    The window for breaking a tie: the tied teams side by side with the points, average, errors and wins, who places first, and how it was decided.

The window shows how the tied teams compare, then asks “Who places 1st?”: click a team for each place in turn. Director has no tiebreak match; you pick. **Undo** takes back the last pick. Write how it was decided in the box **How it was decided (optional)**; at the cut, the box is required and reads “How it was decided (required at the cut)”. Press **Record** when you are done: the button then names the pick. **Cancel** closes the window and records nothing.

The pick is kept, with the time, and the band now has a button **Change the pick**. A decision you recorded stays in the list “Ties you decided”, and only the stage's standings follow it. A correction that changes the tie does not remove your decision, so look at the band again after a correction.

## Ranking {#ranking}

The tile **Ranking used** lists the criteria that order the teams, first to last, and says where the order comes from: set on this stage, the rules' order, or, when no order is set, the standard order. Any tie the order leaves is decided by you. When a quiz-off is in the order, a step after it shows as “skipped: after the quiz-off”.

To change the ranking, move a criterion up or down, remove one, or choose one from **Add a criterion**. A band then shows the Preview: who moves, and “Nothing changes until you keep it.” Press **Keep this ranking** to save it, or **Cancel** to go back. **Use the rules' order** drops the stage's own order and goes back to the rules. A stage's ranking can change until a later stage that takes its teams has matches; after that, the tile says which stage has taken its teams.

!!! screenshot "director-standings-ranking"
    The Ranking used tile, and the preview band over the table after a criterion was moved.

## Matches counted {#counted}

The tile **Matches counted** lists each match that is in the standings, with its number and round, the teams and what each scored. The button **Match record** beside a match opens its [record](match-record.md): every question, every correction, and any protest.

The tile “Ties you decided” lists each decision with who made it and when. A match with no result yet is not listed.

## Read a result file {#read-file}

The button **Read a result file** is for a room that is off the network. Its computer saves every result to a file as well. Choose the file the room saved and press “Count this result”. Counting a file is the same as receiving it from the room, and reading the same file again changes nothing. **Cancel** closes the window before a result is counted, and “Close” after it.

!!! screenshot "director-standings-file"
    The window Read a result file with its Choose a file button.

## Protests and printing {#protests}

The button **Protests** opens the list of protests recorded at the head table; the count of those still waiting for a ruling shows on the button. See [Match record](match-record.md#protests) for how to record and settle a protest. To print a stage's standings, choose **Print and export** in the menu and pick the stage; see [Printing](printing.md).

## Keys {#keys}

- ++tab++ moves between the buttons, the table and the tiles.
- ++ctrl+k++ finds any command by name, such as reading a result file or printing.

## See also {#see-also}

- [Match record](match-record.md)
- [Stages](stages.md)
- [Schedule](schedule.md)
- [Summary](summary.md)
- [Printing](printing.md)

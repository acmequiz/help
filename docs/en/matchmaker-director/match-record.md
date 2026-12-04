# Match record

The Match record is one match in full: who answered each question, what each quizzer scored, every version of the result a room sent, every correction you made, and every protest. You open it from the Standings screen, from a finished match on the Schedule, and from the Protests list. Here you correct a question, record a protest made at the head table, and record the ruling the room's officials gave.

The room's own record is never changed. A correction is kept beside it, with your reason and the time, and the standings follow the correction.

## What you can do here {#what}

- Read what happened on each question, and what each quizzer scored.
- Correct a question, and see what the correction would change before you save it.
- See each result a room sent, and when a newer one came.
- Record a protest made at the head table.
- Record the ruling of the room's officials on a protest.
- See the questions a room flagged.

## The window {#window}

The window is titled with the match, such as “Match 3”. Under the title, one line says the stage, the round, the room, the result's revision and the rules used. A stage's second turn is called “Round 2” on the screen. One chip for each team shows its place, its errors and its score. A mark “Not signed” shows when the result file was not signed by a room's computer.

!!! screenshot "director-match-record"
    The Match record window: the title and line, a chip for each team, the five tabs, and the Questions table.

The button **Rules** opens the rules this match was scored by. When a re-plan has set the match's result aside, a button “Re-plan Match 3” sits beside it and takes you to the Schedule to settle it. **Close** closes the window. At the bottom, the button **Record a protest** starts a protest; see [Protests](#protests) below. The line beside it says where the result came from and what it was.

The window has five tabs: **Questions**, **Quizzers**, **Revisions**, **Protests** and **Flags**.

## Questions and quizzers {#questions}

The **Questions** tab lists the match question by question, with the columns **Question**, **Who answered**, **What happened** and **Points**. A question nobody answered says so.

The **Quizzers** tab lists each quizzer with the columns **Quizzer**, **Team**, **Points** and **Errors**.

## Correct a question {#correct}

When the match is finished and you are looking at the current result, each question has a button **Correct**. Press it to open the correction beside the table. You make one change at a time: who answered, or whether the answer was right or an error. Each correction is kept with your reason; the room's own record stays as it sent it.

!!! screenshot "director-match-correct"
    The Questions table with the Correct panel open for one question, showing Answered by, Ruling, the reason, and what saving does.

1. Press **Correct** beside the question.
2. In **Answered by**, choose who answered, or “Nobody answered”.
3. Under “Ruling”, choose **Correct** or **Error**. The two are off when nobody answered.
4. Write what happened, and who told you, in **Reason (required)**.
5. Read “What saving does”: it lists each team whose score or place would change, or says no team's score or place changes.
6. Press **Save the correction**. **Cancel** closes the panel and keeps everything as it was.

The button is off until something changes and a reason is written, and the line beside it says what is missing. A correction opened from an upheld protest keeps that protest as its reason. After the save, the standings and the summary follow the correction at once.

## Revisions {#revisions}

The **Revisions** tab lists every result a room sent for the match, each as “Result revision 1 · as received”, with a mark on the one in use. Each says which room it came from, when it was sent and read, and the file it came from, and whether the file was signed by a room's computer. A result is kept exactly as the room sent it. When a room sends a newer result after you made a correction, the correction says “The room sent a newer result”, so you can check it still fits.

When the match has corrections, the group **Show** has two buttons: **Current**, the result with your corrections, and **As received**, the result as the room sent it. The standings use the current revision.

## Protests {#protests}

A protest has two parts: the protest itself, and the ruling of the room's officials. Director does not decide a protest. You record what the head table was told, and then the ruling the room gave, by hand.

!!! screenshot "director-match-protests"
    The Protests tab with one protest waiting, its Record the room's ruling button, and the Record a protest form open.

The **Protests** tab lists every protest on the match: the ones made at the head table, and the ones the room logged. Each says what it is about (a question, or the whole match), who made it and why, and its ruling when there is one. A protest the room logged on its own computer shows the room's ruling as it sent it; when the room's ruling and the one you entered differ, both are kept, and a line says they differ.

To record a protest made at the head table:

1. Press **Record a protest** at the bottom of the window.
2. Under “About”, choose **A question** or **The whole match**. For a question, type its number in **Question number**.
3. Write what the coach said, and who is protesting, in **Reason (required)**.
4. Press **Record the protest**. **Cancel** closes the form.

The protest now waits for a ruling. A button on it, “Record the room's ruling”, opens a panel titled with the protest.

1. Choose **Upheld** or **Denied**.
2. Add what the officials said in **Note (optional)**.
3. Read “What saving does”. When the ruling is upheld, it says Director opens the correction with the protest as its reason; you pick the question when the protest names the whole match. The score changes only when you save that correction.
4. Press **Record the ruling**. **Cancel** closes the panel.

The ruling is kept as entered at the head table, with the time. The room's record stays as received.

### The Protests window {#window-list}

The button **Protests** on Standings opens a list of every protest recorded at the head table, for the whole event, with how many are waiting for a ruling. Each row says the match and what it is about, and has a button **Open the record** that opens the match. **Close** closes the list. Recording happens in the match's record, not in the list.

## Flags {#flags}

The **Flags** tab lists the questions the room flagged on this match, each as the room sent it. When the room sent none, the tab says so. Flags go on to the editor; you cannot change them here.

## Keys {#keys}

- ++tab++ moves between the tabs, the table and the buttons.
- ++esc++ closes the window.

## See also {#see-also}

- [Standings](standings.md)
- [Summary](summary.md)
- [Schedule](schedule.md)
- [Printing](printing.md)

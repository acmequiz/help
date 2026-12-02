# Match Review

Match Review shows everything that happened in a match, in order, and lets you take back events that were entered by mistake. It also prints the scoresheet and holds the protests. It is open over the board, and the match keeps running behind it.

## What you can do here {#what}

- Read every event of the match, and find one by its kind or by a word.
- See the match as it was at any event.
- Undo the last event, or everything after an event you pick.
- Print the scoresheet, or save it as a PDF.
- Log a protest, and record the ruling on it.
- Save a summary of the match as a spreadsheet file (see [Export a summary](export.md)).

## Open Match Review {#open}

Right-click the question number on the board, or press ++tab++ to it and then ++shift+f10++, and pick **Match Review...**. The window takes the focus. Press ++tab++ to move between its tabs and buttons, and ++esc++ to close it.

![Match Review on the Events tab, with the team tiles at the top, the event list on the left and the right side waiting for a pick.](../assets/en/review-events.png)

At the top you see the match, whether it is in progress, with the question number, or **Match over**, and the buttons **Undo last event** and **Export summary...**. Under them, one tile for each team shows its score and how many errors (E), fouls (F) and time-outs (TO) it has. The rules of the match and the time it started are on the right of the tiles.

While the match is running, a line says that an undo changes the board and the room displays at once. When the match is over, the line says that undoing its last event reopens it.

## Events {#events}

The **Events** tab lists every event in order. The number on the tab is how many there are. With nothing yet, it says that nothing has happened in this match.

![The Events tab on the Answers filter with one event picked, its table At this point on the right, and the rows that were undone struck through.](../assets/en/review-event-detail.png)

- Press a filter to see one kind: **All**, **Answers**, **Fouls and errors**, **Time-outs** or **Match**.
- Type in **Search events** to find a word. Press **Clear search** to clear it.
- **Show undone** is ticked at first, so undone events show, struck through. They stay in the record. Clear the tick to hide them.
- Press an event, or use ++arrow-up++ and ++arrow-down++ on the list, to see it on the right: its time and question, its team, its quizzer and its detail.
- The table **At this point** shows each team's **Score**, **Errors**, **Fouls** and **TOs** right after that event. A figure in gold is one that has changed since.
- A gold bar marks the last event.

### Undo {#undo}

**Undo last event** takes back the latest event. The same entry is in the question menu on the board, and ++ctrl+z++ does it from the board.

To go back further, pick an event and press **Undo everything after this event**. The event you picked stays. The window then asks to confirm: **Confirm undo** says how many events go, and which question and scores the match returns to. Press **Undo** with the number to confirm, or **Cancel**.

- Undone events stay in the record, struck through. Nothing is deleted.
- Undoing the last event of a match that is over reopens it.
- After the next match has opened, a match can no longer be undone, and the buttons are dimmed.
- An event of an earlier match whose question text has left this laptop is marked closed. The match list and results stay.

## Scoresheet {#scoresheet}

The **Scoresheet** tab shows the match as it prints: one page for a match of one to three teams, and two teams on each page for a match of four, with each quizzer's answers and the running totals, then the protests. Question text, answers, verses and flags are never printed.

![The Scoresheet tab with the Layout box, Save as PDF and Print buttons, and the first page of the match as it prints.](../assets/en/review-scoresheet.png)

- Pick a **Layout** to change the columns and the rows on a page. General is the one that comes with the app.
- Press **Print...** to print. The print dialog of the computer opens.
- Press **Save as PDF...** to save the pages as a PDF file.
- The preview is the size of the paper. A line above the buttons says why the sheet cannot be printed when it cannot.

## Protests {#protests}

A protest is an objection to a call. It is part of the match record and goes with the result. The **Protests** tab lists them in order, with the time, the team, the question, the reason, the ruling and the notes.

![The Protests tab with two protests, one Denied with Change ruling and one Pending with Record ruling, and the form Log a protest on the right.](../assets/en/review-protests.png)

### Log a protest {#log}

You can also log a protest from the board: right-click a team (or press ++shift+f10++ on it), and pick **Log a protest...**. The form there is the same, with the team already chosen.

1. Pick the **Team**, or leave **Whole match** when the protest is not about one team.
2. Type the **Question** number, if it is about one question.
3. Type the **Reason**. For example: answer given after time was called. A protest can be up to 4,000 characters, and ++enter++ in this box adds it.
4. Pick the **Ruling**: **Pending** to start, or **Upheld** or **Denied** when it is already decided.
5. Add **Notes** if you like, then press **Add protest**.

The time is recorded for you. The protest shows at once in the event list and on the scoresheet.

### Record a ruling {#ruling}

A protest that is **Pending** has a **Record ruling** button on its row. Press it, pick **Upheld** or **Denied**, and press **Record ruling** again to save. A protest that has a ruling has **Change ruling** instead.

The ruling is its own event, with its own time. The protest stays as it was.

## Review on the Classic look {#classic}

On the Classic look, Match Review has the same events and the same undo, in capitals: **UNDO last event** and **UNDO to selected event**. Its protest tab has the same form. **Export Summary** is on the Events tab, and **Style**, **Print** and **Save as PDF...** are on the Scoresheet tab, under **Printable scoresheet**.

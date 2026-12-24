# Printing

Print and export makes the documents Director prints for the paper: a sheet for each room, a schedule for each team, the whole day, the room groups for the wall, a blank schedule, the standings of a stage, a bracket chart, and the Director's sheet for the head table. Each one shows first as the pages it will print on, and most also as text you can copy into a spreadsheet. Printing sends nothing to a room and changes nothing in the event.

## What you can do here {#what}

- Choose a document and see its pages before anything prints.
- Narrow a document to one room, one team, one division or one stage.
- Print the pages, or save them as a PDF.
- Save the same information as CSV text for a spreadsheet.
- Print the Director's sheet with the codes the head table needs.

## Open the window {#open}

Choose **Print and export** in the **Current event** group of the menu, or press the same button on the Schedule or on Standings, which opens the window with that screen's document ready. ++ctrl+k++ finds Print by name. The window is a window over your screen, so you can close it and go on where you were.

!!! screenshot "director-printing-dialog"
    The Print and export window: the Document list at the left, the pickers under it, the Format choice, and the preview of the pages at the right.

## Choose a document {#documents}

The list **Document** has one choice for each paper:

- **Room sheet**: one page for each room, with its quizmaster, its room groups and its matches by time.
- **Team schedule**: one page for each team, with when and where it plays, and its quizzers.
- **Whole day**: every room by room group, with its quizmaster, in time order.
- **Room groups sheet**: each group with its rooms, quizmasters, divisions and stages. It is for the wall.
- **Blank schedule**: every stage's rounds, rooms and start times before anyone is known, with placeholders.
- **Standings**: one stage, with its teams by place, its quizzers, and the rules it was scored by.
- “Bracket chart”: each elimination bracket on Letter landscape, with its matches by turn and the teams so far. It is for the wall, and shows in the list only when the event has an elimination stage.
- **Director's sheet**: the codes for the head table; see [The Director's sheet](#sheet).

An official under 18 prints as a first name and a last initial, such as “Leland P.”, on the room sheet, the whole day, the room groups sheet and the Director's sheet. An adult official prints in full.

A line under the list says what the chosen document holds. Depending on the document, the window then asks which part of the event to print:

- **Room** for a room sheet, with **All rooms** first.
- **Team** for a team schedule, with **All teams** first.
- **Room group** for the whole day, with **All room groups** first.
- **Stage** for the standings, with each stage of the event to choose from.
- **Division** for a team schedule, a blank schedule or a bracket chart, with **All divisions** first.
- **Part of the day** for a room sheet or a team schedule: **Whole day**, or **Still to play**, which leaves out matches that are over.
- “Add the bracket chart” for a blank schedule, when the event has an elimination stage.

## Preview and format {#format}

The group **Format** has two choices. **Paper** shows the pages as they will print, dark on white whatever the look of the app, and counts them, such as “3 pages”. Each page says which page of how many it is. A wide table scrolls inside its own box. **CSV text** shows the same information as text with a name for the file. The room groups sheet, the bracket chart and the Director's sheet have no CSV text: that choice is off, and the window says why.

!!! screenshot "director-printing-preview"
    The preview of a room sheet with its page count, and the same document as CSV text.

When a document cannot be made, for example because a stage has no matches yet, the preview says why in a gold line instead of showing pages.

## Print and save {#save}

- **Print** sends the pages to a printer. It is off until the pages are made.
- **Save as PDF** saves the pages as one file. It asks where to put it, and the line beside the buttons says what was saved.
- **Save as CSV** saves the text the same way.
- **Close** closes the window.

When a build cannot save files, the line beside the buttons says so; print the page, or copy the text.

## The Director's sheet {#sheet}

The Director's sheet is one page for the head table. It holds the Event Code for rooms, the helper code and the takeover code, with the hub check, the rooms with their quizmasters and how each is connected, and the backup drive. It is for printing only: the codes stay out of files, so Save as PDF and Save as CSV are off, and the window says so.

!!! screenshot "director-printing-sheet"
    The preview of the Director's sheet with its three codes and the line that says to keep it at the head table.

The sheet shows the **Event Code for rooms**, **Helper code** and **Takeover code**. A room computer enters the Event Code once to join the hub. You change the helper code on Helpers, and the takeover code is printed here only: it is shown as dots on the screen, and the page fills it in while it prints. The sheet needs the hub running, because the hub makes the codes. When the hub is not running, the preview says “Start the hub first: it makes the codes the sheet holds.” When the event has no takeover code yet, it says to make one on Backup and takeover.

Keep the printed sheet at the head table. Anyone with the takeover code and the backup drive can move the event. After you change the helper code or the takeover code, the preview warns that the printed sheet is out of date, and you print a new one.

## Keys {#keys}

- ++tab++ moves between the document list, the pickers, the format and the buttons.
- ++esc++ closes the window.

## See also {#see-also}

- [Schedule](schedule.md)
- [Standings](standings.md)
- [Rooms](rooms.md)

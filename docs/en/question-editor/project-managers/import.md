# Import questions

Import brings questions into a project from a file: a spreadsheet, a text file, a Word document or a PDF. You match the file's columns and values to the project, check every row, and only then import.

Project managers, organization admins and ACME can import into their own organization's projects, and only before the project is first published. After that the page says **This project has been published. Questions can only be imported before the first publish.** Anyone else sees **Only the project manager or an admin can import questions.**

Open **Build › 1 Start › Import from a file**, or choose **Go to Import** on the Import card of 1 Start.

## Start from the template

**Download template** gives you an Excel file made for this project. Its **Questions** sheet has a column for each part of a question, with drop-downs for the book, the type and the collection, and sample rows of each question type. Its **Instructions** sheet explains each column and lists the project's question types.

The template is the surest way: paste your questions into it and import that. The project needs its books first (**Project settings › Books**): the template lists none until then.

## Import a file

1. **1. Choose the file**: choose **Choose a file…**. TSV or tab-separated text, CSV, Excel, Word (.docx) and PDF files can be imported. The file is read in your browser. For a workbook with several sheets, choose the one to import under **Sheet**.
2. **2. Match the columns**: for each part of a question (**Collection**, **Book**, **Chapter**, **Verse**, **Verse to**, **Type**, **Question**, **Answer**, **Notes**), choose the file's column, or **N/A** when the file has none. Check **The first row holds column names** when it does. The question and the answer must each have a column.
3. **3. Match the values**: match each type in the file to one of the project's types, and choose the **Default collection** for rows with no collection. Map each of the file's collections to one of the project's.
4. **4. Choose how to import**: set the options (see below).
5. **5. Check and import**: look over **First questions, as they will import**, choose **Check**, read the report, then choose **Import N questions**.

![Import after Check: the preview of the first questions, the summary line and the flagged rows.](../../assets/en/import-check.png)

Your type and collection choices are remembered for your organization, so the next file with the same values starts with them.

A Word document or PDF laid out as lines ("1:1 Question? Answer") shows **2. How the lines were read** instead of the columns: each line that starts with a reference became a question. To set the columns by hand, choose **Choose the columns yourself**.

Fixed the file in another program? **Reload file** reads it again and keeps your sheet, columns, types and book letters. **Choose another file…** starts over with a new file.

## Let AI help

- **Suggest with AI**, beside **2. Match the columns** and beside the types, proposes a match. Nothing changes until you choose **Use these**, and the window says what the suggestion cost.
- **Read with AI** is for a PDF whose questions the importer can't find, such as a scan. When the importer finds none, it offers **Read with AI** first; otherwise **Read with AI instead** sits under **Questions missing or split wrongly?** The AI reads a few pages at a time, the cost shows as it goes, and you can **Stop**. It is charged to your AI key or the organization's allowance. Check what it read before you import.

## Types, collections and book letters

- A type code the project doesn't have can be made with **Create all N as stubs**: each stub type has only its code. Give it a name and its rule in **Project settings › Question style**.
- A collection the file names that the project doesn't have can be made with **Create all N**.
- When questions end with references such as "J 3:16", the importer asks which book each letter means, since letters differ from file to file. Choose a book for each, or **Not a reference (leave the text)**. The references are taken out of the text and become the question's references.

## The check report

**Check** reads every row and nothing is imported yet. The summary counts the rows ready, duplicates, rows with errors and rows repaired. Under **Show**, see the flagged rows by group:

- Errors, not imported until fixed: a book not in this project, a verse the project doesn't have, a type or collection not matched, no question or no answer.
- Duplicates: the same question at the same verse, earlier in the file or already in the project.
- Repairs, made for you: for example a reference taken out of the answer.
- Set aside: rows worded as quotes this project makes from its Quote Lists.
- Warnings, imported waiting for sign-off: for example a quote's first words that occur more than once in the text.

Click a row to edit it; your edits go into the check and the import. **Save edits (N)** also writes them to a -FIXED copy of the file. After editing, choose **Check** again.

## Options

- **Skip duplicates** (checked at first): leaves out each duplicate. Cleared, each duplicate is imported as a separate copy.
- **Skip quote questions (this project makes them from its Quote Lists)**: checked at first when the project makes its quote questions; rows worded like those quotes are set aside.
- **Unique-point marker**: a character the file puts where a question becomes unique. It's taken out; the editor works out the unique point itself.
- **Import as pending edits (each needs sign-off) instead of approved**.
- **Make a Quote List from the quote rows**, under the name you give.

## Undo an import {#undo-an-import}

Each import is kept as one batch. Until the project is first published, you can delete it with all its questions: open **Import history** on 1 Start, find the import under **Past imports** and choose **Delete**. It can't be undone.

## Remove all questions {#remove-all-questions}

**Remove all questions** puts a project back to where it was before any question was imported or written. It is for starting over, for example when you have tried an import several times and want a clean project again, and not for taking out a few questions (use [Undo an import](#undo-an-import) or [Change many at once](change-many.md) for that).

Only ACME staff have this button. You won't see it on your Import page or on 1 Start, and no one else in your organization will either. If a project needs a fresh start, ask ACME.

For ACME staff, a red card at the bottom of Import, and of 1 Start once the project has questions, holds it. It is there only before the project's first publish.

1. Choose **Remove all questions**.
2. Read the window. It lists what goes: every question with its edits, sign-offs, comments, AI work and history, and every import, so that **Past imports** is empty.
3. Type the project's name, then choose **Remove all questions** again. **Cancel** closes the window and changes nothing.

A green note says how many questions were removed.

What to know:

- It can't be undone.
- What stays: the books, question types, style guide, collections and targets, Quote Lists, team and assignments, milestones, team chat and the project's status.
- Quote questions come back. They are made again from the Quote Lists, and the note says how many.
- A question that another project still uses stays in that project.

## When the file doesn't import right

If the preview looks wrong, choose **Report an import issue**. If an import fails, the editor offers the same report itself (**This file didn't import**). Say what looks wrong if you like, then **Send to ACME**: ACME fixes the importer and lets you know.

The file goes with the report only if you check the box that names it (**Let ACME see questions.xlsx**, with your file's name). It is kept privately and deleted when the problem is fixed. Without it, ACME sees only the error, the file name and its size. Meanwhile, the template always imports.

## Leaving before you import

If you leave the page with a file read but not imported, the editor asks first: **Leave** or **Stay**.

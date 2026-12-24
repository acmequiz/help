# Rules

The Rules screen holds the rules each division of the event plays by. Director only reads rules and never changes them: you add the rules an event uses, read them in plain words, and see which division uses which.

## What you can do here {#what}

- See the rules that are in this event, and which divisions use them.
- Download official rules from the list.
- Import rules from a file.
- Read any rules in plain words, and search them.

## Rules in this event {#here}

The tile **On this computer** lists the rules in this event, with a count such as “1 in this event”. Each row gives the rules' name, its **Version**, its **Kind** and **Used by**: the divisions that play by it, or “Not used yet”. The names of the rules are part of the rules, not words of Director, so they read as the organization wrote them. “Official” is a set from the official list; **Local** marks rules that came from a file on this computer.

!!! screenshot "director-rules-here"
    The Rules screen with the On this computer tile: a table of rules with their version, kind and Used by.

With no rules in the event yet, the tile says to download an official one below, or import one from a file.

### Read in plain words {#read}

Press **Read in plain words** on a row to open the rules in a window. The window shows the rules' name, where they came from, and every rule in numbered sections. Type in **Search the rules** to narrow the list; the count beside the box says how many rules match. Press **Close** when you are done. Press the × beside the box to clear the search.

!!! screenshot "director-rules-plain-words"
    The plain-words window, with the search box, a count, and the rules in numbered sections.

## Official rules {#official}

The tile **Official rules** lists the official rules Director offers, with a count such as “3 to download”. Type in **Search the official rules** to find one. Press **Download** on a row to add it to this event. A line says it was added, or that it is already in the event. Rules already in the event show “On this computer” instead of a button.

!!! screenshot "director-rules-official"
    The Official rules tile, with the search box and a table of rules with Download buttons.

When this build lists no official rules, the tile says to import rules from a file for now.

## Import from a file {#import}

Press **Import from a file** to add rules from a file on this computer. In the window **Import rules from a file**, choose the **Rules file**: a NextGEN rules file. One line says what Import will do, or why it cannot. Press **Import** to add the rules to this event as they are, marked Local. Press **Cancel** to change nothing. Director never changes an imported file.

!!! screenshot "director-rules-import"
    The Import rules from a file window, with the file box and the Import button.

## Divisions {#divisions}

The tile **Divisions** says **Which rules each division plays by**: each division with its rules. A new stage starts with its division's rules, unless the stage defaults on [Stages](stages.md#defaults) give every new stage the same rules.

!!! screenshot "director-rules-divisions"
    The Divisions tile, with each division and the rules it plays by.

## Read-only {#read-only}

The tile **Read-only** says that Director reads rules and never changes them. Rules stay exactly as they were added, so a match always plays by the rules it started with. To use different rules, add a new version as rules of their own.

## Keys {#keys}

- ++tab++ moves between the buttons and the lists, and ++enter++ presses a button.
- ++esc++ closes a window and changes nothing.
- ++ctrl+k++ finds any command by name.

## See also {#see-also}

- [Getting started](getting-started.md)
- [Keys](keys.md)

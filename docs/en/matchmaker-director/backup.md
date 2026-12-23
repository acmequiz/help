# Backup and takeover

Backup and takeover is where you make sure the event survives if this computer fails. You pick a backup drive, Director copies the event to it a few seconds after every change, and another computer with Director can take over from that drive with the takeover code. It is in the **Current event** group of the menu.

Do this before the event starts, and keep the director's sheet at the head table.

## What you can do here {#what}

- Pick the backup drive, or change it.
- See when the last copy was made and what is copied.
- Read what to do if this computer fails.
- Show or hide the takeover code, and print the director's sheet.
- Make a new takeover code.

## The backup drive {#drive}

The tile **Backup drive** starts with no drive picked, and says that every change is copied to the drive a few seconds after it is made, so another computer can take over if this one fails. Press **Pick the backup drive** and choose the drive or a folder on it. Once a drive is picked the button reads **Change the drive**.

The tile then shows these rows:

- **Drive**: the drive's name, and whether it is copying, or was taken out.
- **Last copy**: when the last copy was made, or “Not copied yet”.
- **What is copied**: the event folder, with the setup, teams, check-in, schedule and its revisions, and results.
- **Not copied**: the takeover code. It stays on this computer and on the director's sheet; the drive holds only what checks it.

If the drive is taken out, the tile says when copying stopped. Plug it in and the copying goes on.

!!! screenshot "director-backup-drive"
    The Backup drive tile after a drive is picked, with its rows.

## The event folder {#folder}

The tile **Event folder** shows where everything about the event lives. The folder is chosen when the event is made. Director writes to it at once on every change, and the backup drive copies it.

## If this computer fails {#fails}

The tile **If this computer fails** lists the four steps. Take the backup drive to any computer with Director, choose **Take over as hub** and type the takeover code from the director's sheet. Rooms and helpers reconnect by themselves with the codes they have, and every match and result on the drive comes along, so nothing is typed again. See [Events](events.md) for taking over as hub.

!!! screenshot "director-backup-fails"
    The tile with the steps to take over if this computer fails.

## The takeover code {#code}

The tile **Takeover code** holds the code that opens the backup on another computer. The hub's first start makes it, with the Event Code and the helper code; until then the tile says so and offers **Open Rooms**, where you start the hub.

- **Show** reveals the code, and **Hide** covers it again. Anyone with the backup drive and this code can move the event, so keep the director's sheet at the head table.
- **Print the director's sheet** prints the page with the codes. It prints only and never saves a file. Read more in [Printing](printing.md).
- **New takeover code** makes a new code. Director first asks “Make a new takeover code?” and says that the old code stops working at the next backup, within seconds, and that the director's sheet still has it. Press **Make a new takeover code** to go on, or **Cancel**. Then print the director's sheet again. Rooms and helpers already joined are not affected.

If this computer cannot keep the takeover code, a gold band says so. Print the director's sheet now; after Director closes, make a new code to see it again.

!!! screenshot "director-backup-code"
    The Takeover code tile with the code shown and the confirm to make a new one.

## See also {#see-also}

- [Events](events.md): taking over as hub and restoring.
- [Rooms](rooms.md): starting the hub.
- [Printing](printing.md): the director's sheet.
- [Helpers](helpers.md): the helper code.

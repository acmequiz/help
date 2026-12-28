# Backup and takeover

Backup and takeover is where you make sure the event survives if this computer fails. You pick a backup drive, Director copies the event to it a few seconds after every change, and another computer with Director can take over from that drive. The director signs in on that computer, or readies it before the event. It is in the **Current event** group of the menu.

Do this before the event starts, and ready a second computer.

## What you can do here {#what}

- Pick the backup drive, or change it.
- See when the last copy was made and what is copied.
- See whether takeover is ready, and remove a readied computer.
- Deal with backup drives that still open with an old takeover key.
- Print the director's sheet.
- Read what to do if this computer fails.

## The backup drive {#drive}

The tile **Backup drive** starts with no drive picked, and says that every change is copied to the drive a few seconds after it is made, so another computer can take over if this one fails. Press **Pick the backup drive** and choose the drive or a folder on it. Once a drive is picked the button reads **Change the drive**.

The tile then shows these rows:

- **Drive**: the drive's name, and whether it is copying, or was taken out.
- **Last copy**: when the last copy was made, or “Not copied yet”.
- **What is copied**: the event folder, with the setup, teams, check-in, schedule and its revisions, and results.
- **Not copied**: the takeover key. It stays in this computer's key store, with your ACME account and on the computers readied for this event. The drive holds it only locked.

!!! screenshot "director-backup-drive"
    The Backup drive tile after a drive is picked, with its rows.

### When the drive is taken out {#drive-out}

A band says the backup drive was taken out, and when. Nothing is being backed up, so a takeover would start from the last copy. Plug the drive back in, or pick another one. The tile's row says when copying stopped, and copying goes on once the drive is back.

### When nothing new is copied {#drive-problem}

A band says why, and what to do:

- A damaged file on the drive. The band names the file and says that it is damaged, or that something else is in its place. Delete that file on the drive, and Director copies again by itself. You can also pick another drive.
- A newer computer has saved to the drive. This computer does not write over it. Pick another drive.
- The drive holds a newer copy of the event than this computer does. Director writes nothing to it, for example when an older copy of the event folder was put back on this computer by hand. Pick another drive.
- Backups are paused. This computer can't keep the event's key. Restart Director. If the band stays, no other computer can take over from this one.
- The drive could not be written to. Check the drive, or pick another one.

The tile can also say that a backup drive still holds phone numbers or emails that Director took out of an event on this computer, or photos of an event you removed from it. It names the drive as it was when last plugged in. Keep that drive in a safe place, or erase it when you no longer need that copy. If the drive has a lock switch and photos are still on it, unlock it and plug it in again.

## The event folder {#folder}

The tile **Event folder** shows where everything about the event lives. The folder is chosen when the event is made. Director writes to it at once on every change, and the backup drive copies it.

## Takeover {#ready}

The tile **Takeover** says whether another computer can take over, by sign-in or with a readied computer. It shows **Takeover ready** or **Takeover not ready**, with when Director last checked. Director checks again at each sync. When it is not ready, the tile says why. Once the event is closed, it says so at once.

Takeover is ready only when Director knows that the backup drive has this event's takeover key.

Ready a second computer before the event. On that computer, sign in as the director, plug in this event's backup drive, open **Take over as hub** and press **Ready this computer**. It can then take over even with no internet. See [Events](events.md#take-over).

The tile lists the readied computers, each with when it was readied and a button to remove it. When Director can't ask the cloud copy, it says that the list needs internet and the ACME account of the event's director. When you sign out, the list and **Takeover ready** go until you sign in again.

!!! screenshot "director-backup-ready"
    The Takeover tile with one readied computer.

### When takeover is not ready {#why}

- No takeover key yet. Director puts the key in the cloud copy at the event's first sync from this computer. That needs internet and the ACME account of the event's director.
- Director can't tell whether the backup drive has the key. Plug the drive in. Director checks it and writes the key if it is missing.
- The drive does not have the key yet. While the drive is plugged in, Director tries again about each minute.
- A file on the drive is damaged, or something else is in its place. The tile names the file. Delete it on the drive, and Director writes the key while the drive is plugged in. Or pick another drive.
- Ready this computer again. The tile says so when the readying on this computer can't be opened.
- The cloud copy does not hold the key. Until it does, signing in on another computer does not open a drive written with that key.
- No internet, or a busy cloud copy. Director checks again when it can. If the cloud copy takes no more takeover requests for now, this can take up to a day.
- Sign in. Sign in with your ACME account.
- Another computer took over as hub. Takeover is made ready on that computer.

### Remove a computer {#remove}

1. Press **Remove** next to the computer, and confirm.
2. Director makes a new takeover key for the backup drives and the cloud copy. The key on the removed computer stops working on each backup drive once that drive is plugged in here and Director has copied to it again.
3. Director asks **Was this computer lost or stolen?** If it was, answer **Yes** and [restore the event](events.md#restore) to make new keys. Old backup drives and the removed computer no longer open the restored event.

A removed computer can still take over by signing in with your ACME account.

On a computer that another computer has taken over from, this computer writes no new takeover key on the backup drives. The removed computer's key stops working on a drive once the drive is plugged into the computer that took over and Director has copied to it there, or once you wipe the drive.

If Director says it could not tell whether the computer was removed, look again when this computer is online. If the computer is still in the list, remove it again.

### Drives with the old key {#old-drives}

After you remove a computer or reopen the event, a backup drive that was not plugged in still opens with the old takeover key. The tile lists such drives, with when each was last copied.

- Plug each one in and choose it as the backup drive, so Director copies to it again, or wipe it. The tile's line says what to do first when there is something else, such as connecting this computer to the internet.
- After you wipe a drive, press **It’s wiped**. A drive still plugged in with the old takeover file on it can't be marked wiped.
- If a drive that is plugged in can't be read, nothing is marked. Unplug it, plug it in again and try again. If Director still can't read it, wipe it or destroy it, then try again with it unplugged.
- A drive that is a copy of an up-to-date drive is said to be one. Plug it in without that one.

A drive that was copied outside Director may not be listed. Director can only check drives that Windows can open, so a drive that Windows asks to format, or does not show, must be wiped or destroyed.

If Director's notes about the backup drives are damaged, the tile says so. Plug in each backup drive of the event and choose it as the backup drive, or wipe it. On a computer that was taken over from, plug each drive into the computer that took over instead. Then press **All drives done**. If Director can't read or save its notes, keep Director open. If the line stays, restart the computer.

## The director's sheet {#sheet}

The tile **Director’s sheet** makes one page for the head table. It holds the Event Code, the hub check, the rooms and the backup drive. Press **Print the director’s sheet**. It prints only and never saves a file. The hub's first start makes the Event Code; until then the tile says so and offers **Open Rooms**, which opens [Results](rooms.md#hub), where you start the hub. Read more in [Printing](printing.md#sheet).

!!! screenshot "director-backup-sheet"
    The Director's sheet tile with its Print the director's sheet button.

## If this computer fails {#fails}

The tile **If this computer fails** lists the steps:

1. Take the backup drive to any computer with Director.
2. Choose **Take over as hub** and sign in as the event's director, or use a computer readied for this event, which takes over even with no internet.
3. Rooms and helpers reconnect by themselves.
4. Every match and result on the drive comes along, and nothing is typed again.

See [Events](events.md#take-over) for taking over as hub.

!!! screenshot "director-backup-fails"
    The tile with the steps to take over if this computer fails.

## See also {#see-also}

- [Events](events.md): taking over as hub and restoring.
- [Rooms](rooms.md): starting the hub.
- [Printing](printing.md): the director's sheet.
- [Helpers](helpers.md): joining and the Event Code.

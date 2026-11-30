# YouTube Publish and Verify

## Keep local and published separate

- Treat a finished local file and a scheduled or live video as different states.

- Report the local file path, size and duration as local progress only.

- Never report a video as done, live or changed on YouTube until YouTube Studio shows it.

- Name the exact state in every update, using local file, scheduled or live.

## Verify channel, category and description before upload

- Open YouTube Studio in the browser profile for that channel and read the channel name in Studio before uploading.

- Use one browser profile per channel because profiles isolate YouTube sessions. Use p60a133bee5ce for CourtsideCultureTV, p3a2415f967be for TITIK BUTA and pb382e8ec84e3 for How Companies Die, each verified on 18 Nov 2026 to hold only that channel session.

- A sign-in does not travel between browser windows even on the same profile. Run the upload in the exact browser window where the user signed in, and do not open a second upload window on the same profile expecting the session to follow.

- If the upload must run from a different window, ask the user to sign in directly in that window first, then read the channel name in Studio in that window before uploading.

- Do not report a sign-in as done until Studio in that same window shows the signed-in channel. Do not report an upload as running or done until Studio in that same window shows the video with its Dijadwalkan status.

- Start the upload promptly after sign-in in that window because an idle upload window can close after about two hours.

- Check the category field on every upload because Studio defaults it to Hewan dan Peliharaan. Set it to Pendidikan for TITIK BUTA and How Companies Die and to Sports for CourtsideCultureTV, and read it back in the Content list after upload.

- Check the category on Shorts too because the default applies to Shorts as well as long videos.

- Remove the plus minus sign and the greater than sign from the description before upload because Studio rejects them. Replace the plus minus sign with words such as sekitar and the greater than sign with words such as lebih dari.

- Check the description length before upload because YouTube rejects descriptions longer than 5,000 characters. Trim it to under 5,000 characters in the packaging file before the upload, keeping the hook, chapters, links and all key facts.

- Count uploads in the previous 24 hours before starting a batch because the limit behaves like a rolling window of about 10 uploads in 24 hours, not a simple calendar day reset.

- Treat the rolling window as a working hypothesis, not a verified rule, because one earlier case does not fit it. Five uploads on 19 Nov plus five more on 20 Nov reached 10 in 24 hours and the next upload was blocked even though it was only the sixth upload of that Pacific day.

- Never schedule two packages of five videos within 24 hours of each other. Schedule a blocked batch retry more than 24 hours after the last upload of the previous package and in a new Pacific day.

## Upload and schedule in YouTube Studio

- Upload through YouTube Studio in browser.browse because no YouTube upload connector is connected for this channel. Carry the exact approved file, title, description, thumbnail and schedule time into the browser task.

- Use the schedule time the user approved, in WIB, and do not invent a better time.

- Pick a Shorts thumbnail from the three preset frames Studio offers because Studio offers no free frame picker for Shorts. Design the opening two seconds of a Short to be a likely preset frame, and accept the best of the three when the frame you wanted is not offered.

- Wait for processing to finish, then read the video back in the Studio Content list. Confirm the status reads Dijadwalkan with the correct date and time in WIB before reporting success, and return the public link with its date and time in WIB.

## Replace a scheduled video

- Tell the user plainly that a scheduled video cannot have its file swapped in place. Ask for approval for the exact replacement before touching the scheduled video.

- Upload the new file as a new video with the same schedule time the user approved. Verify the new upload in the Studio Content list and confirm its Dijadwalkan status and link, then delete the old scheduled video only after the new one is verified.

- Change a title, description or thumbnail on a scheduled video in place instead, because those fields can be edited without a new upload.

## Recover from a rejected upload

- Check the file size first when the browser rejects an upload. Compress a rejected large file with CRF 30 and check frames from the compressed file before uploading it again, and treat the CRF 30 result as one observed workaround, not a general size limit.

- Stop retrying on the same day when YouTube blocks an upload for reaching the daily limit. Offer the user the choice between one time verification and waiting 24 hours, and record which choice the user made and the retry time.

- Keep the automatic thumbnail when Studio blocks a custom thumbnail pending advanced verification, and do not keep retrying the upload for the thumbnail alone. Replace the thumbnail later after verification is complete because a thumbnail can be changed on a scheduled video without a new upload.

- Record that verification is pending and that it also raises the daily upload limit once complete, then surface the pending decision once in the next report instead of asking the user again in every turn.

## Available connectors

- Use muse.connector_search to find other connectors and muse.skill_search to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with Custom Connectors and MCPs, or build a custom connector.

## Websites

- Use YouTube Studio at studio.youtube.com for uploading and scheduling videos. Carry the exact approved file, title, description, thumbnail and schedule time into the browser task and verify the Dijadwalkan status and link there.

## Alternatives for better results

- Ask the user to approve the exact file and schedule time before any upload, so a later change does not force a replacement upload.

- Keep the old scheduled video until the replacement is verified, so a failed replacement never leaves the slot empty.

- Start a login gated browser task only when the user is ready to fill in the login at that moment. Do not restart a browser task that expired while waiting for a login because the same wait repeated three times for a ChatGPT thumbnail login.

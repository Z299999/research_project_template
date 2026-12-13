# Course Project Deliverables: Requirements, Appendix, Package, Video

**When to use:** a course project, or any graded or reviewed submission, with these traits:
- several deliverables, such as a short report, an appendix, code and a recorded presentation;
- limits on pages and minutes;
- a team uploading the same thing.

The source was a four-week, two-person graduate course project: a 4-page report in IEEE format, a
2–3 minute narrated video, an appendix and code. All of it went into one archive. The
experiments started early and went well. Most of the late cost came from packaging and from
requirements, and none of it from the science.

## Main Principle

**Read every requirement source in week one, and keep the list as a checklist.** The deliverables
are the grade. Any one requirement found late costs a night.

## 1. Requirements audit (week one, then again at day −2)

- **Read every source that states requirements**, in full:
  - the syllabus;
  - the project handout;
  - the submission page;
  - the rubric;
  - any example projects.

  In the source project, the syllabus and the handout disagreed on the video length (1–3 min
  against 2–3 min). The submission page listed only "Report, Video". The appendix appeared in
  the syllabus alone. It was found the day before the deadline, when the owner asked "does the
  course say what we must submit?", and an 80-page appendix was written that night.
- **Make one table:** requirement, source, current state, met or not. Where sources differ,
  meet the strictest: the shortest limit, and the union of the deliverables.
- **Put the limits in the build.** Fail the build if the page count or the video length is over
  the limit. The first video cut ran 3:06 against a 3:00 limit and was trimmed only after
  it had been posted.
- **Convert the deadline to local time** and write it at the top of the checklist (see `c017`).

## 2. Short report, long appendix

A page limit binds the main text, not the evidence. This is how PNAS-style supplements work:
the paper is a few pages, and the appendix can run to dozens.

- **The appendix holds every experiment, including the results cut from the report.** The cut
  log (`c017`) tells you what goes there.
- **Map every number in the report to its source:** the experiment, the result file and the
  script. Corrections found while building this map go in the appendix as well. In the source
  project the map found two: a run count, and one condition that had been re-run.
- **Code and data listings, if the course wants the code in the document.** Print each core
  source file, each experiment script and each result CSV verbatim. Use `fvextra`:

  ```latex
  \usepackage{fvextra}
  \newcommand{\codefile}[1]{\VerbatimInput[fontsize=\scriptsize,breaklines=true,
    breakanywhere=true,frame=single,numbers=left]{#1}}
  ```

  Leave out course-provided helpers, figure-only scripts and LaTeX sources, and say in one
  line that they are left out.
- **Write the appendix in the report's language and terms** (`tools/termcheck.py`).

## 3. The submission package

- **One archive, byte-identical for every team member.** If each member uploads separately,
  share one file and its checksum. Do not rebuild it twice.
- **What goes in:**
  - the top level holds the report and appendix PDFs and a README that says what each item is;
  - `video/` holds the video and its subtitles;
  - `code/` holds the sources, the experiment scripts, the result files and `requirements.txt`.

  Leave out run outputs, caches, drafts and scratch scripts.
- **It must run standalone.** Unpack it into an empty directory and run its self-test. Tests
  that need files the package may not ship, such as course-provided code, skip with a message
  instead of failing.
- **Owner's privacy:**
  - no repository URL unless the owner chooses to share the code;
  - no personal paths;
  - no collaborator comments or chat references in docstrings.
- **If the submission page and the handout list different items**, one archive that contains
  everything satisfies both. Say which file answers which item.

## 4. Presentation video from a raw recording

1. **Transcribe the raw recording first**, for example with Whisper, with word timestamps. Cut
   on the transcript:
   - retakes and false starts (keep the last clean take);
   - laughter;
   - long pauses.
   Edit from the transcript, not by scrubbing the video.
2. **Make subtitles** from the transcript of the *cut* video.
3. **Add a pointer** that moves to whatever is being discussed, so viewers can follow along. It
   should look hand-held:
   - eased, slightly curved paths;
   - small jitter at rest;
   - never a straight constant-speed line.
4. **Keep cue times in one table in the build script**, and derive the total length from the
   cut. Assert the length against the limit.
5. **Check the ending** by transcribing the last 20 s of the final file. A trim can clip the
   last word.
6. **Re-render the figures shown in the video from the vector PDFs at 300 dpi.** Do not reuse
   the low-resolution PNG previews.

## 5. Sharing with a collaborator

- **Test a link as the recipient would.** A link to an attachment that opened in the browser
  instead of downloading cost the collaborator a round trip. Serve files as downloads.
- **Never overwrite something already shared.** A revision is a new post or folder that names the
  one it supersedes. The collaborator may already have downloaded the old one.
- **A collaborator's request on the shared page can be a work order.** When the collaborator owns
  the simulation side, their requests are run and posted back. Outward actions, such as email,
  still need the owner's yes (`c017`).

## 6. Estimating time

Quote the agent's execution time, not a human estimate. "Two to three days" for a baseline
experiment was a human estimate. The owner pointed out that the agent would take hours or less,
and the plan changed.

## Checklist

- [ ] All requirement sources read; one table of requirement / source / state; strictest limit taken
- [ ] Page and length limits asserted by the build
- [ ] Appendix: all experiments, cut results, number-to-source map, corrections, listings
- [ ] One archive, identical for all members; README; unpacked and self-tested in an empty directory
- [ ] No repository URL, personal paths or private comments in the package
- [ ] Video: cut on the transcript, subtitles from the cut, pointer cues, length asserted, ending re-transcribed
- [ ] Shared links tested as the recipient; revisions are new, never overwrites

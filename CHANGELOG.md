# CHANGELOG

## [v0.1.0] - 2026-07-11

### Added

- Added a literature-aligned visual Psychomotor Vigilance Task.
- Added random 2-10 s response-stimulus intervals with premature-response detection.
- Added a five-digit dynamic millisecond counter, 65 s no-response rule, and 500 ms RT feedback.
- Added false-start, lapse, no-response, valid-response, and RT outcome fields.
- Added Chinese participant instructions, trigger mappings, QA, scripted simulation, and sampled simulation profiles.
- Added curated reference, parameter, stimulus, and paradigm-logic audit artifacts.

### Changed

- Replaced the generated generic trial scaffold with the PVT-specific state machine.
- Kept condition generation, response capture, triggers, timing windows, and phase data on PsyFlow public APIs.

### Fixed

- Removed template conditions, prompts, feedback, and controller logic that did not belong to PVT.


## Audit 2026-12-12

Formal sessions have 90 events. An ISI press cancels target presentation and uses code 21. A response on the target always uses code 31, even when anticipatory. Target RT below 100 ms is a false start, above 500 ms is a lapse, and both boundaries are ordinary valid responses. Lapses contribute to valid RTs. Missing or anticipatory responses have no response_speed_hz. A session without any valid RT shows a dash. false_start_rt is relative to the phase of the early press.

The only condition is standard. The runtime samples each 2–10 s interval independently. The seed controls the block schedule, not the physical delays. Record the observed ISI duration and validate the display and keyboard on the collection device. Counter digits are a visual cue. Use the recorded RT for analysis.

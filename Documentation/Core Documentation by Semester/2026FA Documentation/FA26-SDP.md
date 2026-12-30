# CD Spectrometer Software Development Plan (FA26)

Version 5.0 · 12/11/2026

## Table of Contents

- [1. Introduction](#1-introduction)
  - [1.1 Purpose](#11-purpose)
  - [1.2 Scope](#12-scope)
  - [1.3 Definitions, Acronyms, and Abbreviations](#13-definitions-acronyms-and-abbreviations)
  - [1.4 Document References](#14-document-references)
  - [1.5 System Overview](#15-system-overview)
- [2. Project Overview](#2-project-overview)
  - [2.1 Project Purpose, Scope, and Objectives](#21-project-purpose-scope-and-objectives)
  - [2.2 Assumptions and Constraints](#22-assumptions-and-constraints)
  - [2.3 Project Deliverables](#23-project-deliverables)
  - [2.4 Evolution of the Software Development Plan](#24-evolution-of-the-software-development-plan)
- [3. Project Organization](#3-project-organization)
  - [3.1 Organizational Structure](#31-organizational-structure)
  - [3.2 External Interfaces](#32-external-interfaces)
  - [3.3 Roles and Responsibilities](#33-roles-and-responsibilities)
- [4. Management Process](#4-management-process)
  - [4.1 Project Estimates](#41-project-estimates)
  - [4.2 Project Plan](#42-project-plan)
    - [4.2.1 Iteration Objectives](#421-iteration-objectives)
    - [4.2.2 Releases](#422-releases)
    - [4.2.3 Project Schedule](#423-project-schedule)
    - [4.2.4 Project Resourcing](#424-project-resourcing)
  - [4.3 Project Monitoring and Control](#43-project-monitoring-and-control)
    - [4.3.1 Requirements Management](#431-requirements-management)
    - [4.3.2 Quality Control](#432-quality-control)
    - [4.3.3 Reporting and Measurement](#433-reporting-and-measurement)
    - [4.3.4 Risk Management](#434-risk-management)
    - [4.3.5 Configuration Management](#435-configuration-management)
- [5. Miscellaneous](#5-miscellaneous)
  - [5.1 Open Items](#51-open-items)
  - [5.2 Changes from the FA22 SDP](#52-changes-from-the-fa22-sdp)
  - [5.3 Revision History](#53-revision-history)

---

## 1. Introduction

This Software Development Plan (SDP) sets out how the Fall 2026 team will maintain and continue to expand upon the Circular Dichroism Spectrometer (CD Spec) web application for Dr. Shanen Sherrer. It is updated from the previous 2022 SDP, matching the FA26 SRS and SDD.

### 1.1 Purpose

The SDP is the top-level plan for the project. It describes the development approach, schedule, staffing and controls, and is the document managers use to direct the work.

- The Project Manager uses it to direct and track the project.
- Quality Assurance and Documentation (QA) team members use it to see what testing and documentation is due and when.
- Research and Development (R&D) team members use it to see what to build and in what order.
- The client uses it to understand how the teams will deliver the application.

### 1.2 Scope

This SDP covers the CD Spec project and its documents, code and deployed application. It defines the plan for the R&D and QA teams. The plan depends on the requirements in the Software Requirements Specification (SRS).

### 1.3 Definitions, Acronyms, and Abbreviations

| Term | Meaning |
| --- | --- |
| CD Spec | Circular Dichroism Spectrometer |
| CSV | Comma-separated values, one of the two upload formats |
| QA | Quality Assurance and Documentation team |
| R&D | Research and Development team |
| SDD | Software Design Description |
| SDP | Software Development Plan |
| SRS | Software Requirements Specification |
| STP | Software Test Plan |
| TM | Traceability Matrix |
| SMCM | St. Mary's College of Maryland |

### 1.4 Document References

| Document | Version | Date |
| --- | --- | --- |
| Software Requirements Specification | 5.0 | 11/6/2026 |
| Software Design Description | 5.0 (cover page reads 4.0) | 11/6/2026 |
| Software Test Plan | 1.3 | 12/9/2026 |
| Traceability Matrix | 3.2 (not yet updated for FA26) | 2/8/2023 |

### 1.5 System Overview

CD Spec is an online database that lets instructors and students upload, store, compare and graph spectra from protein-DNA experiments. It runs as a Django web application in Chrome, Edge and Firefox, on desktop and mobile.

Three account types control access:

- **Public:** can view and download data that has been released to the public.
- **Student:** can search, view, download, upload and edit data, under administrator supervision.
- **Administrator:** has full access to all data, public or restricted.

Users can sign in with a CD Spec account or with a Google account. Uploads are CSV or text files. Graphs are drawn with Plotly and include a multigraph view that overlays several data sets.

## 2. Project Overview

The FA26 team revises an existing application rather than building a new one, so the objectives centre on security, accessibility, graphing controls and refreshed documentation.

### 2.1 Project Purpose, Scope, and Objectives

| Planned objective |
| --- |
| Maintain the online database for protein-DNA spectral data |
| Support Public, Student and Administrator accounts, including Google sign-in for SMCM users |
| Let users upload and download data as CSV or text files |
| Let users compare data sets, including the multigraph view |
| Make the graph controls usable from the keyboard, with zoom, pan and reset |
| Harden sign-in and secrets handling (failed-login lockout, no secrets in git) |
| Provide setup and start-up scripts so new developers can run the app quickly |
| Bring the SRS, SDD, STP and Traceability Matrix up to date for FA26 |

### 2.2 Assumptions and Constraints

| Assumptions and constraints |
| --- |
| Only members of the Fall 2026 capstone course work on development and documentation |
| The application is a Django 4.2 web app backed by PostgreSQL, with Plotly for graphs |
| Each developer works on a personal Google Cloud VM using an SMCM account and VS Code Remote Development |
| All work happens on issue branches named `<issue number>-<username>` and is merged into `development`; no one commits directly to `main` or `development` |
| Requirements come from the client, Dr. Sherrer, and are recorded in the SRS |
| The project has no monetary budget |
| The production host and final deployment date are to be confirmed with the Project Manager |

### 2.3 Project Deliverables

| Deliverable | Version | Date | Status |
| --- | --- | --- | --- |
| Software Requirements Specification | 5.0 | 11/6/2026 | Released |
| Software Design Description | 5.0 | 11/6/2026 | Released |
| Software Test Plan | 1.3 | 12/9/2026 | Released |
| Software Development Plan | 5.0 | 12/11/2026 | This draft |
| Traceability Matrix | 4.0 | To be confirmed | Open; last release is 3.2 (2/8/2023) |
| Executable software | FA26 release | To be confirmed | In development |

### 2.4 Evolution of the Software Development Plan

| Date | Version | Remarks |
| --- | --- | --- |
| 9/17/2020 | 1.0 | First release by the 401 team |
| 2/3/2021 | 2.0 | Second release by the 402 team |
| 10/31/2022 | 3.0 | FA22 update release |
| 2/6/2023 | 4.0 | Referenced by the FA26 SRS; the file is not in the repository |
| 12/11/2026 | 5.0 | FA26 update (this document) |

## 3. Project Organization

The team is split into Research and Development (R&D) and Quality Assurance and Documentation (QA), working under the Project Manager. Titles and team size below need the Project Manager's confirmation; the contributions listed come from the FA26 repository history.

### 3.1 Organizational Structure

R&D builds and maintains the application. QA writes and maintains the SRS, SDD, STP and Traceability Matrix, and tests the application against the SRS. Both teams use the same GitHub repository, issue tracker and `development` branch, and meet during class sessions and in SCRUM meetings.

### 3.2 External Interfaces

- **Client:** Dr. Shanen Sherrer provides requirements, constraints and acceptance feedback.
- **Project Manager:** Dr. Simon Read supervises both teams and is the channel between the teams and the client.

### 3.3 Roles and Responsibilities

| Person | FA26 contribution | Role |


## 4. Management Process

The project runs on a single-semester cycle with no monetary cost, tracked through GitHub issues and branches. The remaining FA26 work is the Traceability Matrix update and the final application release.

### 4.1 Project Estimates

- **Estimated cost:** $0
- **Estimated time:** one semester (Fall 2026)
- **Estimated delivery:** to be confirmed with the Project Manager; the STP was finalised on 12/9/2026

### 4.2 Project Plan

#### 4.2.1 Iteration Objectives

1. **Set up and secure:** developer setup and start-up scripts, secrets guidance, failed-login lockout (November).
2. **Improve graphing and access:** keyboard-accessible graph toolbar, zoom, pan and reset, upload permissions (late November to early December).
3. **Document and release:** SRS and SDD (11/6), STP (12/9), SDP, Traceability Matrix and final application release (December).

#### 4.2.2 Releases

- **Primary release:** the FA26 application, deployed from `development` once QA signs off against the STP.
- **Patch release:** a follow-up build that fixes defects found after delivery, if needed.

#### 4.2.3 Project Schedule

Progress to date, newest first:

| Date | Milestone |
| --- | --- |
| 12/11/2026 | SDP updated to v5.0 (this document) |
| 12/10/2026 | FA26 STP moved into the FA26 documentation folder; duplicate older copies removed |
| 12/9/2026 | STP v1.3 finalised |
| 12/7/2026 | Keyboard-accessible graph toolbar and graph reset button added |
| 11/30/2026 | Zoom and pan overhaul for the multigraph |
| 11/23/2026 | Failed-login lockout (django-axes) and file-upload permission controls added |
| 11/16/2026 | Guide to keeping secrets out of git added |
| 11/6/2026 | SRS v5.0 and SDD v5.0 released |
| 11/2/2026 | Setup and start-up scripts added |

Still open: Traceability Matrix v4.0 and the final release date.

#### 4.2.4 Project Resourcing

The team is a Project Manager, a client contact, an R&D group and a QA group. Headcount per group and any special training are to be confirmed. All developers complete the setup guides in the `docs` folder before their first change.

### 4.3 Project Monitoring and Control

#### 4.3.1 Requirements Management

The SRS holds every requirement, and the Traceability Matrix links each one to its tests and Python files. Any change to a requirement is recorded in the SRS and the Traceability Matrix in the same release.

#### 4.3.2 Quality Control

QA tests the application against the STP in unit, integration and system stages. Each tester works on an issue branch, never on `main` or `development`. Every defect is written to the error log and opened as a GitHub issue, and the QA team reviews the log together at an agreed date.

#### 4.3.3 Reporting and Measurement

Testers file a bi-weekly report and raise defects at SCRUM meetings. The error log is pushed to `development` weekly. The team tracks open and closed issues and the pass/fail status of tests in the Test Tracker.

#### 4.3.4 Risk Management

Risks are reviewed at least once per iteration. Current risks:

| Risk | Mitigation |
| --- | --- |
| Traceability Matrix lags the SRS (last release 2/8/2023) | Assign an owner and date for v4.0 |
| Document versions and dates disagree (SDD cover vs. revision table, SRS reference to SDP 4.0) | Correct each document when next released |
| Secrets committed to git | Follow the secrets guide; keep `SECRET_KEY` out of the repository |
| Production host and final date unconfirmed | Confirm with the Project Manager and client |

#### 4.3.5 Configuration Management

All source, tests, data files and documents live in the CDSpecCollab GitHub repository. Work happens on branches named `<issue number>-<username>`, created from `development`, and is merged back into `development` by pull request. Change requests are GitHub issues. Django migrations are versioned with the code.

## 5. Miscellaneous

Six items need the Project Manager's input before this plan is final, and the sections below record what changed from FA22 and the document's history.

### 5.1 Open Items

- [ ] Confirm each team member's role and the team size (section 3.3, 4.2.4)
- [ ] Confirm the production host and the final delivery date (sections 2.2, 4.1)
- [ ] Set an owner and date for Traceability Matrix v4.0 (section 2.3)
- [ ] Decide whether SDP version 4.0 (2/6/2023) should be recovered from the original Drive files
- [ ] Correct the SDD cover version (reads 4.0; revision table reads 5.0)
- [ ] Add the Phase Plan diagram from the FA22 SDP if the team still wants one

### 5.2 Changes from the FA22 SDP

- Replaced FA22 dates, staffing and objectives with FA26 ones.
- Updated the system overview and technology notes to the Django, Plotly and Google sign-in application.
- Updated document references to SRS 5.0, SDD 5.0, STP 1.3 and Traceability Matrix 3.2.
- Removed the "JSOC" definition and file type; the SRS specifies CSV and text uploads.
- Replaced the 2020-2021 phase-by-phase schedule tables with a dated progress log.
- Replaced the placeholder monitoring text with the practices in the STP and repository guides.

### 5.3 Revision History

| Date | Version | Description | Author(s) |
| --- | --- | --- | --- |
| 9/17/2020 | 1.0 | 401 SDP first release | Annette Orr, Braden Clough, Cameron Carpenter, Edward Park |
| 2/3/2021 | 2.0 | 402 SDP updated release | Annette Orr, Christopher Beatrez, Faith Meyer, Edward Park |
| 10/31/2022 | 3.0 | 401 SDP update release | Mathias Boddicker, Marian Marteja, Jordan Reece, Gavin McDonald, Liam Pratt, Victor Riley |
| 2/6/2023 | 4.0 | Update release (file not in repository) | Not recorded |
| 12/11/2026 | 5.0 | FA26 update | FA26 team (authors to be added) |

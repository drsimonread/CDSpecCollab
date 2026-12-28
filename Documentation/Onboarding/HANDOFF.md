##1. Project Snapshot

 # What is CDspec?
  CdSpec is a Django based web app where instructors and students can uplload, stoe, compare, 
  and graph circular dichroism spectrometer runs. The client is Dr. Shanen Sherrer. The Project Manager
  is Dr. Simon Read. 

 # Users and Data
   There are three different account types (Public, student, and administator.) Each upload is a 
   CSV stored with visibility flags and prahped using plotly. Sign-in works with a CD Spec or good account.

  # Status as of 12/11/2026 (end of FA26 semester)
   Google Sign-in
    Status - working
    Evidence - Sign-in authorization error was fixed, issue 9 was closed on 12/7

   Multigraph selection by keyboard
    Status- working
    Evidence - server error was fixed on issue 10 which was closed on 12/2. a checkbox selection 
    was also added which was issue 46

   Local start-up
    status - working
    evidence - start.sh was added in issue 25. issue 31 which was a blank page bug was 
    closed on 12/4

   Admin sign-in protection
    status - working
    evidence - issue 40 closed on 11/23

   Documentation
    status - in progress
    evidence - the SRS, SDD, STP and SDP have all been updated for FA26 CdSpec. 
    Issue 15 which is the traceability matrix is currently still open.

   Automated tests
    status - 
    evidence - 

   Where does Cd Spec run?
      CdSpec runs on a live website - cdspeccollab.smcm.edu which is hosted by SMCM OIT.
      The site uses both Django and PostreSQL. Developers use their own personal Google
      Cloud VMs to run the site. 
    
## 2. Access and Ownership
   There are multiple service needed to work on CD Spec. Access requests go through our project
     manager, Dr. Simon Read. 

   Services Needed for Cd Spec developers
     Github - drsimonread/CDSpecCollab
     Used for - source code, issues, documentation

   Github Student Developer Pack
     Used for - Free Copilot and tools for students on the team

   Google Cloud
     Used for - personal virtual machines used to run the Cd Spec live website
     
     

## 3. Getting running
   New and returning members of capstone should follow the guides posted in the Documentation/Onboarding folder, 
     starting with Documentation/Onboarding/00-start-here.md in order to make sure they are fully set up and prepared
     to contribute to the project. There are 15 guides in the Documentation/Onboarding folder for students to reference. 

   How to run the app 
       start.sh in the repository root directory creates a python virtual environment with pyenv. 
       The Django server runs on port 8000. 

## 4. How the system works
   The design of the CdSpec system is documented in the following files.
     
   Document - FA26-SRS.md 
   What it covers - Requirements

   Document - FA26-SDD.md
   What it covers - Architectur, data flow

   Document - FA26-STP.md
   What is covers - test plan and tracker

   Document - FA26-Traceability-Matrix.md
   What it covers - Requirments to test code and mapping
     
## 5. Current work in progress

  Templates, CSS, accesibility
  Issues - issue43 phase 4, issue 45 phase 5, issue 6 CSS, issue 13 and 32 accessibility

  Tests and compliance
  Issues - issue 14 automated tests, issue 11 GDPR

  Documentation
  Issues - issue 15 traceability matrix

## 6. known bugs/issues
  Documentation on current known bugs.issues can be found in dev_docs/clean-up-plan.md


## 8. Advice

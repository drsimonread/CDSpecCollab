

| Circular Dichroism Spectrometer Software Test Plan  Version 1.3 12/9/26 401 Quality Assurance & Documentation Team |
| :---: |

**Table of Contents**

**[1\. Introduction	2](#1-introduction)**   
* [1.1 Purpose	2](#11-purpose)   
* [1.2 Scope	2](#12-scope)   
* [1.3 Definitions, Acronyms, and Abbreviations	2](#13-definitions-acronyms-and-abbreviations)   
* [1.4 Document References	2](#14-document-references-14-document-references)   
* [1.5 System Overview	3](#15-system-overview)   

[**2\. Requirements to Be Tested	3**](#2-requirements-to-be-tested)   

[**3\. Testing Approach	3**](#3-testing-approach)   
* [3.1 White Box Testing	3](#31-white-box-testing)   
* [3.2 Black Box Testing	4](#32-black-box-testing)   

[**4\. Test Process	4**](#4-test-process)   
* [4.1 Unit Testing	4](#41-unit-testing)   
* [4.2 Integration Testing	4](#42-integration-testing)   
* [4.2 System Testing	4](#43-system-testing)   

[**5\. Reporting and Corrective Action	4**](#5-reporting-and-corrective-action)   

[**6\. Test Environment	5**](#6-test-environment)   
* [6.1 Unit Testing Environment	5](#61-unit-testing-environment)   
* [6.2 System Testing Environment	5](#62-system-testing-environment)   

[**7\. Test Procedures	5**](#7-test-procedures)   

[**8\. Miscellaneous:	6**](#8-miscellaneous)

**Revision History**

| Date | Version | Description | Author(s) |
| :---: | :---: | :---: | :---: |
| 10/23/2022 | 1.0 | Created STP Template | Eythan Jenkins |
| 11/9/2022 | 1.1 | Added Legacy, Unit, and System Test Bases | Eythan Jenkins, CD Spec QA Team |
| 02/08/2023 | 1.2 | Updated document | CD Spec QA Team |
| 12/7/2026 | 1.3 | Edited and Updated Document | Ji-Young Hartman, Claudia Woodbury |

# **1\. Introduction** 

## **1.1 Purpose**

The purpose of this Software Test Plan (STP) is to define all testing procedures that shall be implemented in the testing of the Circular Dichroism Spectrometer (CD Spec) application.

## **1.2 Scope**

The purpose of this STP document is to detail any and all test cases associated with the CD Spec application. All plans and specific steps that will be taken during the testing process shall be documented here. This document will be utilized by both the Research and Development (R\&D) and Quality Assurance (QA) teams to test all possible cases within the scope of the CD Spec application.

## **1.3 Definitions, Acronyms, and Abbreviations** 

| CDSpec | Circular Dichroism Spectrometer; the application |
| :---- | :---- |
| QA | Quality Assurance |
| R\&D | Research and Development |
| SRS  | Software Requirements Specification  |
| STP  | Software Test Plan |
| UM | User Management |

## **1.4 Document References** {#1.4-document-references}

| STP Testing log | Document containing test details and specifics |
| :---- | :---- |

## **1.5 System Overview** 

The CDSpec software shall be a functional database housed within a constructed web application. This software shall be utilized by both instructors and students to monitor spectral changes in structure between protein-DNA interactions. Users of this web application shall be able to create three forms of user accounts. These accounts include a public user account, a student user account, and an administrator account, each of which have specific abilities assigned to them as well as some limitations imposed. A public user account may only view protein-DNA data submitted by account types with more permissions. Public accounts may not edit data in any way or submit data themselves. A student user account may view and submit protein-DNA data. Once submitted, the student account may not edit the data in any way. An administrator account has full permissions, meaning that this account type may perform all functions of the database, including: viewing the data within the database, uploading and submitting of user data, as well as editing of any data contained within the database.

---

# **2\. Requirements to Be Tested** 

Requirements to be tested are defined within the Software Requirements Specifications (SRS) document, currently at version 3.0. The SRS shall be updated in future to reflect any changes made by the client or the Research and Development team over the course of this project’s duration.

* Login (SRS 2.1.1)  
* User Creation (SRS 2.2)  
* Password Recovery (SRS 2.3)  
* Page Navigation  
* Database Search Engine (SRS 2.5.2)  
* Data Comparison (SRS 2.5.4)  
* Data Upload (SRS 2.5.5)  
* Data Editing (SRS 2.5.5.1)

---

# **3\. Testing Approach** 

## **3.1 White Box Testing** 

* Database functionality

## **3.2 Black Box Testing** 

QA members working on CD Spec shall test the functionality of the CD Spec application. The team will test all possible requirements that have been implemented into the application. Tests will include higher priority and core functions such as:

* Application Access (in various testing environments/browsers)  
* Account Creation  
* Data Search  
* Data Upload, valid and invalid files  
* Data Graphing

---

# **4\. Test Process**

## **4.1 Unit Testing** 

Unit testing shall be the first stage of testing and shall be done to ensure that the integration stage can combine the pieces of the program together into a more finalized product. Unit testing will be done primarily to ensure that each specified unit is able to execute its desired functionality and produce the correct outcome.

## **4.2 Integration Testing** 

Integration Testing shall follow after Unit testing, where QA members should see whether each integration test specified in the Testing Tracker is able to be executed.

## **4.3 System Testing**

The application at this stage will be tested within different test environments by several different members of the QA team. The application must function in different web browsers as well as by different users.

---

# **5\. Reporting and Corrective Action** 

All errors found will be recorded on the error log document. The QA member shall also create a new issue for the error on the GitHub repo. The errors will also be recorded in the tester’s bi-weekly report and SCRUM meeting. Furthermore, at an agreed upon date, the entire QA team should review the error log document to update which errors have been resolved and are still pending. These changes to the error log should be pushed to development weekly.

---

# **6\. Test Environment**

## **6.1 Unit Testing Environment** 

Unit Testing shall be performed on the QA tester’s computer using VS code. Before conducting their first ever test, the QA tester shall ensure they have completed all set-up steps, which are located in the **docs** folder within the CDSpec Github repo. They shall also create a new branch with the name **“\<issue number\>-\<username\>”**, as per the requirements listed in docs, to run their tests. Under no circumstances shall testers conduct their tests on the main or development branches. Extraordinary environments shall be recorded in the testing procedures themselves, and shall be followed accordingly.

## **6.2 System Testing Environment**

The System testing environment shall follow the same set-up and general specifications described in section 6.1. The exception; however, is that all system tests shall be performed in a browser or multiple browsers as specified by the test’s procedures.

# **7\. Test Procedures**

The **"STP Testing Tracking"** and **"Test Results Template"** documents shall list all testing procedures and to track the testing process. The documents shall take note of the following information:

* **Test \#**: An ID number associated with the test. Composed of an abbreviation of the SRS heading test is associated with and a unique number to differentiate it from other tests.  
* **SRS \#:** The respective SRS requirement associated with the test.  
* **Test Author:** The name of the person who wrote the test.  
* **Date:** The date of when the test was written.  
* **Test Evaluator:** The name of the person conducting the test.  
* **Evaluation Date:** The date of when the test was evaluated.  
* **Previous Evaluation Date:** Should the test go through multiple versions, the date of when the test was previously evaluated.  
* **Version Number:** The version number of the test.  
* **Test Purpose:** A short description of the purpose of the test.  
* **Test Procedures:** A step by step process describing the steps needed to take place to properly evaluate the test.  
* **Measure of Success:** A short description of what a successful test should result in.  
* **Pass/Fail:** A section to denote is the test evaluation Passed or Failed  
* **Failed Result:** Short description of what happened instead of the expected result  
* **Comment:** Any additional comments/updates about the test.


# **8\. Miscellaneous:** 

No miscellaneous information at this time.

# Student Counter Application - Firebase Cloud Firestore

**Course:** Mobile Application Development (CS02310) — Fall 2026  
**Department of Software Engineering, The University of Lahore**  
**Assignment 04:** Firebase Cloud Firestore - Student Counter Application  
**Technology:** Android Studio, Java, XML, Firebase Cloud Firestore, Material Design 3  

---

## 📌 Project Overview
The **Student Counter Application** is an Android mobile application developed in Java and XML that stores student records in **Google Firebase Cloud Firestore**. Each saved student record is assigned a strictly sequential document ID (`Student-01`, `Student-02`, `Student-03`, and so on). 

The application features:
1. **Interactive Counter Control Module**: Manual **Increment (+)**, **Decrement (-)**, and **Reset (↻)** counter controls with real-time zero-latency local state rendering.
2. **Student Input & Validation Screen**: Collects Student Name and Section with dynamic field validation and keyboard IME actions.
3. **Fast Persistent Counter Architecture**: Timeout-guarded persistent strategy (Firestore counter metadata document + local `SharedPreferences` cache) ensuring the counter **never resets** across app restarts and **never hangs**.
4. **Retrieve & Display Module**: Real-time snapshot listening, instant search/filtering by Name or Section, pull-to-refresh, empty state view, and document deletion capability.

---

## 🚀 Key Features

* **Interactive Counter Control Module**: Manually increment, decrement, or reset the current counter index directly from the main screen dashboard.
* **Sequential Document ID Generation**: Saves records formatted as `Student-01`, `Student-02`, `Student-03`, `Student-04`, etc.
* **Fast & Reliable Counter Persistence**: Hybrid persistent strategy with a 2.5-second timeout guard to prevent long loading screens.
* **Real-time Search Filter**: Live search on the student records display screen to filter records by Name, Section, or Document ID.
* **Record Deletion**: Tap the delete icon on any student card to remove records from Cloud Firestore.
* **Input Validation & Soft Keyboard Control**: Auto-hides soft keyboard on save and clears error states dynamically as the user types.

---

## 🛠️ Tools & Technologies

* **IDE**: Android Studio
* **Language**: Java
* **UI Layouts**: XML (Material Design 3 Components)
* **Backend Database**: Firebase Cloud Firestore
* **Build System**: Gradle (Kotlin DSL `build.gradle.kts` & Version Catalog `libs.versions.toml`)
* **Architecture Components**: `RecyclerView`, `DiffUtil`, `SwipeRefreshLayout`, `SharedPreferences`

---

## 🔧 Firebase & Project Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/StudentCounter.git
cd StudentCounter
```

### 2. Configure Firebase Cloud Firestore
1. Go to the [Firebase Console](https://console.firebase.google.com/).
2. Create a new Firebase project named **Student Counter**.
3. Add an Android app using the package name: `com.example.studentcounter`.
4. Download your project's `google-services.json` file.
5. Place the `google-services.json` file inside the `app/` directory of this Android project:
   ```
   StudentCounter/
   └── app/
       └── google-services.json
   ```

### 3. Configure Firestore Security Rules
In Firebase Console, navigate to **Firestore Database** > **Rules** and set test rules:
```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if true;
    }
  }
}
```

### 4. Build and Run
Open in **Android Studio**, sync Gradle, and run on an Android emulator or connected device.

---

## 🧪 Demonstration & Test Cases

| Test Case | Action | Expected Result | Actual Result | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Test 1** | Save three different student records. | Records appear in Firestore as `Student-01`, `Student-02`, and `Student-03`. | Saved as `Student-01`, `Student-02`, and `Student-03`. | **PASSED** |
| **Test 2** | Close & reopen the application, then save another record. | Next ID continues correctly as `Student-04` (does not restart at `Student-01`). | Saved as `Student-04`. Counter sequence maintained. | **PASSED** |
| **Test 3** | Tap "View All Students" button. | Opens display screen and renders all saved student records in a list. | All records and details (`Student-01`, `Student-02`, etc.) displayed. | **PASSED** |
| **Test 4** | Attempt to save with one or both fields empty. | App halts saving, highlights empty field(s), and displays validation Toast. | Save blocked; validation Toast displayed. | **PASSED** |
| **Test 5** | Use Increment (+), Decrement (-), or Reset. | Adjusts counter value instantly and updates next ID preview. | Counter value adjusts instantly without loading lag. | **PASSED** |

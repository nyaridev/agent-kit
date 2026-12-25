import { Section, Toggle, TimePicker, DayPicker, Slider, Button } from "../ui";

// Settings screen. Every label below is still a placeholder.
export function SettingsScreen() {
  return (
    <>
      {/* Push and email messages */}
      <Section title="Section 1">
        {/* Daily push notification reminding the user to study */}
        <Toggle label="Toggle A" setting="dailyReminderPush" />
        {/* Push sent in the evening when today's goal isn't met and the streak would break */}
        <Toggle label="Toggle B" setting="streakWarningPush" />
        {/* Weekly email with study stats */}
        <Toggle label="Toggle C" setting="weeklyEmail" />
      </Section>

      {/* When reminders go out */}
      <Section title="Section 2">
        <TimePicker label="Time X" setting="reminderTime" />
        <DayPicker label="Dropdown Y" setting="reminderDays" />
      </Section>

      {/* Study preferences */}
      <Section title="Section 3">
        {/* Minutes per day the user wants to study, 5 to 60 */}
        <Slider label="Slider Z" setting="dailyGoalMinutes" min={5} max={60} />
        {/* Show romaji under Japanese text */}
        <Toggle label="Toggle D" setting="showRomaji" />
        {/* Play audio automatically on each new card */}
        <Toggle label="Toggle E" setting="autoplayAudio" />
      </Section>

      {/* The account */}
      <Section title="Section 4">
        {/* Downloads a ZIP of the user's study history */}
        <Button label="Button 1" action="exportData" />
        <Button label="Button 2" action="logOut" />
        {/* Permanently deletes the account and all progress */}
        <Button label="Button 3" action="deleteAccount" variant="danger" />
      </Section>
    </>
  );
}

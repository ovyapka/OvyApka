import { StatusBar } from "expo-status-bar";
import { useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";

import { api } from "@/api/client";

/**
 * Skeleton screen. Replace with real navigation (login -> calendar -> ...).
 * The same component renders on web and on native (iOS / Android) via Expo.
 */
export default function App() {
  const [status, setStatus] = useState<string>("Pripravené");

  async function checkApi() {
    setStatus("Kontrolujem API…");
    try {
      await api.getEvents();
      setStatus("API odpovedá ✅");
    } catch (err) {
      setStatus(`Chyba: ${(err as Error).message}`);
    }
  }

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Hotel Academy</Text>
      <Text style={styles.subtitle}>Evidencia odborného výcviku</Text>

      <Pressable style={styles.button} onPress={checkApi}>
        <Text style={styles.buttonText}>Skúsiť spojenie s API</Text>
      </Pressable>

      <Text style={styles.status}>{status}</Text>

      <StatusBar style="auto" />
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#f5f8fa",
    alignItems: "center",
    justifyContent: "center",
    padding: 24,
  },
  title: { fontSize: 28, fontWeight: "700", color: "#0f3d5c" },
  subtitle: { fontSize: 16, color: "#44596a", marginTop: 4, marginBottom: 28 },
  button: {
    backgroundColor: "#0f3d5c",
    paddingVertical: 12,
    paddingHorizontal: 20,
    borderRadius: 8,
  },
  buttonText: { color: "#fff", fontSize: 16, fontWeight: "600" },
  status: { marginTop: 20, color: "#44596a" },
});

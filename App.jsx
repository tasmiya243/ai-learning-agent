import { useState } from "react";

function App() {
  const [profile, setProfile] = useState("");
  const [result, setResult] = useState("");

  const analyzeProfile = async () => {

   

    try {

      const response = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          hobbies: profile,
          interests: profile,
          goal: profile,
          schedule: profile,
        }),
      });

      const data = await response.json();

      

      console.log(data.analysis);

      setResult(data.analysis);

      alert("Result state updated");

    } catch (error) {

      alert("ERROR: " + error);

      console.error(error);

    }
  };

  return (
    <div style={{ padding: "30px" }}>
      <h1>AI Learning Agent</h1>

      <textarea
        rows="10"
        cols="70"
        placeholder="Tell me about yourself..."
        value={profile}
        onChange={(e) => setProfile(e.target.value)}
      />

      <br />
      <br />

      <button onClick={analyzeProfile}>
        Analyze Profile
      </button>

      <br />
      <br />

      <h2>Learning Analysis</h2>

      <pre>{result}</pre>
    </div>
  );
}

export default App;
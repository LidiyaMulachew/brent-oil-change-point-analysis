import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [changePoint, setChangePoint] = useState([]);

  useEffect(() => {
    axios
      .get("http://127.0.0.1:5000/change-point")
      .then((response) => {
        setChangePoint(response.data);
      })
      .catch((error) => console.error(error));
  }, []);

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h1>Brent Oil Price Analysis Dashboard</h1>

      <h2>Detected Change Point</h2>

      {changePoint.map((item, index) => (
        <div key={index}>
          <p><strong>Date:</strong> {item.change_point_date}</p>
          <p><strong>Mean Before:</strong> ${Number(item.mean_before).toFixed(2)}</p>
          <p><strong>Mean After:</strong> ${Number(item.mean_after).toFixed(2)}</p>
          <p><strong>Percentage Change:</strong> {Number(item.percentage_change).toFixed(2)}%</p>
        </div>
      ))}
    </div>
  );
}

export default App;
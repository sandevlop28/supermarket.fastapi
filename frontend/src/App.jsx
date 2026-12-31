import { useState, useEffect } from "react";
import client from "./api/client";

function App() {
  const [status, setStatus] = useState("Loading...");

  useEffect(() => {
    client
      .get("/health")
      .then((response) => {
        setStatus(response.data.status);
      })
      .catch(() => {
        setStatus("Connection Failed");
      });
  }, []);

  return (
    <div className="tw:min-h-screen tw:flex tw:items-center tw:justify-center tw:bg-gray-100">
      <div className="tw:bg-white tw:p-8 tw:rounded-xl tw:shadow-lg tw:text-center">
        <h1 className="tw:text-3xl tw:font-bold tw:text-blue-700">
          Supermarket Management
        </h1>

        <p className="tw:mt-4 tw:text-lg">
          API Status: {status}
        </p>
      </div>
    </div>
  );
}

export default App;
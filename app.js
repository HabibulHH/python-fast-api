import express from "express";
import axios from "axios";
import { z } from "zod";

const app = express();
app.use(express.json());

const CONSUMER_URL = "http://localhost:9000/consume";

const Payload = z.object({
  id: z.number().int(),
  name: z.string(),
  value: z.number(),
});



app.get("/students", (req, res) => {
  res.json({
    students: [
      { id: 1, name: "Alice", age: 20 },
      { id: 2, name: "Bob", age: 22 },
      { id: 3, name: "Charlie", age: 21 },
    ],
  });
});

app.listen(8000, () => console.log("listening on :8000"));

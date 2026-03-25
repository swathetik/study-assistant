const express = require("express");
const multer = require("multer");
const axios = require("axios");
const path = require("path");

const router = express.Router();

const storage = multer.diskStorage({
  destination: function (req, file, cb) {
    cb(null, "uploads/");
  },
  filename: function (req, file, cb) {
    cb(null, Date.now() + "-" + file.originalname);
  },
});

const upload = multer({ storage });

router.post("/upload", upload.single("pdf"), async (req, res) => {
  try {
    const filePath = path.resolve(req.file.path);

    // Call AI summarization service
    const aiResponse = await axios.post(
      `http://localhost:8000/summarize`,
      null,
      {
        params: { file_path: filePath },
      },
    );

    res.json({
      message: "File uploaded and summarized successfully",
      summary: aiResponse.data.summary,
      file: req.file.filename,
    });
  } catch (error) {
    console.error(error);
    res.status(500).json({ error: "AI summarization failed" });
  }
});

module.exports = router;

import axios from "axios";

const API_BASE = "http://localhost:5000"; // change if deployed

export const predictSolar = async (imageFile) => {
    const formData = new FormData();
    formData.append("image", imageFile);

    const response = await axios.post(
        `${API_BASE}/predict`,
        formData,
        { headers: { "Content-Type": "multipart/form-data" } }
    );

    return response.data;
};

export const getTrades = async () => {
    const response = await axios.get(`${API_BASE}/p2p`);
    return response.data;
};

"use client";
import { useState } from "react";
import axios from "axios";
import Sidebar from "../components/Sidebar";
import { useParams, useRouter } from "next/navigation";

export default function Home() {
  const [prediction, setPrediction] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchPrediction = async () => {
    const router = useRouter();

    setLoading(true);
    setError(null);

    const token = localStorage.getItem("access_token");

    if (!token) {
      router.push("/");
      return;
    }

    try {
      const headers = {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      };
      const response = await axios.post(
        "http://localhost:8000/api/predicao/predict",
        { headers }
      );

      // Pega apenas a previsão
      const apiPrediction = response.data.predictions[0];
      setPrediction(
        `Valor Previsto RPM: ${apiPrediction.valor_previsto_rpm.toFixed(6)}`
      );
    } catch (err: any) {
      console.error(err);
      setError("Erro ao buscar previsão. Tente novamente.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col items-center justify-center min-h-screen p-6 bg-gray-50">
      <Sidebar />
      <div className="bg-white rounded-lg shadow-lg p-8 w-full max-w-2xl">
        <h1 className="text-3xl font-bold text-center mb-8 text-gray-800">
          Previsão de Manutenção
        </h1>

        <div className="text-center">
          <button
            onClick={fetchPrediction}
            disabled={loading}
            className={`px-8 py-4 rounded-lg font-semibold text-lg transition-all duration-200 ${
              loading
                ? "bg-gray-400 cursor-not-allowed"
                : "bg-blue-600 hover:bg-blue-700 hover:shadow-lg"
            } text-white`}
          >
            {loading ? (
              <div className="flex items-center gap-2">
                <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
                Buscando Previsão
              </div>
            ) : (
              "Obter Previsão"
            )}
          </button>
        </div>

        {error && (
          <div className="mt-6 p-4 bg-red-100 border border-red-400 text-red-700 rounded-lg">
            {error}
          </div>
        )}

        {prediction && (
          <div className="mt-8 p-6 bg-green-50 border border-green-200 rounded-lg text-center">
            <p className="text-xl text-gray-900">{prediction}</p>
          </div>
        )}
      </div>
    </div>
  );
}

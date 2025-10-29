"use client";

import { useState } from "react";
import axios from "axios";

type Pump = {
  id: number;
  code: string;
  location: string;
};

type Model = {
  id: number;
  type: string;
};

interface LinkModelPumpModalProps {
  showLinkModal: boolean;
  setShowLinkModal: (value: boolean) => void;
  pumps: Pump[];
  models: Model[];
}

export default function LinkModelPumpModal({
  showLinkModal,
  setShowLinkModal,
  pumps,
  models,
}: LinkModelPumpModalProps) {
  const [selectedPump, setSelectedPump] = useState<number | "">("");
  const [selectedModel, setSelectedModel] = useState<number | "">("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState(false);

  if (!showLinkModal) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    setError(null);
    setSuccess(false);

    const token = localStorage.getItem("access_token");
    if (!token) {
      setError("Usuário não autenticado.");
      return;
    }

    try {
      const headers = {
        Authorization: `Bearer ${token}`,
        "Content-Type": "application/json",
      };

      const payload = {
        machine_id: selectedPump,
        model_id: selectedModel,
        activate: true,
      };

      await axios.post("http://localhost:8000/api/model_machine/register", payload, {
        headers,
      });

      setSuccess(true);
      setSelectedPump("");
      setSelectedModel("");
      setTimeout(() => setShowLinkModal(false), 1200);
    } catch (err: any) {
      console.error("Erro ao vincular modelo e bomba:", err);
      setError("Falha ao vincular. Verifique os dados e tente novamente.");
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-40 flex justify-center items-center z-50">
      <div className="bg-white w-[420px] rounded-lg p-6 shadow-lg">
        <h2 className="text-xl font-semibold mb-4 text-gray-800">
          Vincular modelo à bomba
        </h2>

        <form onSubmit={handleSubmit} className="flex flex-col gap-4">
          {/* Dropdown de bombas */}
          <div>
            <label className="text-gray-700 text-sm font-medium">
              Selecione a bomba
            </label>
            <select
              value={selectedPump}
              onChange={(e) => setSelectedPump(Number(e.target.value))}
              className="w-full border border-gray-300 rounded-md p-2 mt-1 text-gray-800"
              required
            >
              <option value="">-- Escolha uma bomba --</option>
              {pumps.map((pump) => (
                <option key={pump.id} value={pump.id}>
                  {pump.code} - {pump.location}
                </option>
              ))}
            </select>
          </div>

          {/* Dropdown de modelos */}
          <div>
            <label className="text-gray-700 text-sm font-medium">
              Selecione o modelo
            </label>
            <select
              value={selectedModel}
              onChange={(e) => setSelectedModel(Number(e.target.value))}
              className="w-full border border-gray-300 rounded-md p-2 mt-1 text-gray-800"
              required
            >
              <option value="">-- Escolha um modelo --</option>
              {models.map((model) => (
                <option key={model.id} value={model.id}>
                  {model.type}
                </option>
              ))}
            </select>
          </div>

          {error && <p className="text-red-600 text-sm">{error}</p>}
          {success && (
            <p className="text-green-600 text-sm">
              Vinculação realizada com sucesso!
            </p>
          )}

          <div className="flex justify-end gap-2 mt-4">
            <button
              type="button"
              onClick={() => setShowLinkModal(false)}
              className="border border-gray-400 px-4 py-2 rounded-md text-gray-600 hover:bg-gray-100"
            >
              Cancelar
            </button>
            <button
              type="submit"
              disabled={isSubmitting}
              className="bg-[#FF4B4B] hover:bg-[#e13f3f] text-white px-4 py-2 rounded-md transition disabled:opacity-60"
            >
              {isSubmitting ? "Enviando..." : "Vincular"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

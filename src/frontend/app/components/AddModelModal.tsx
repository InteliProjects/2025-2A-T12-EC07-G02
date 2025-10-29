"use client";

import React, { useState } from "react";
import axios from "axios";
import { RiQuestionLine } from "react-icons/ri";
import { useParams, useRouter } from "next/navigation";

type AddModelModalProps = {
  showAddModel: boolean;
  setShowAddModel: React.Dispatch<React.SetStateAction<boolean>>;
};

export default function AddModelModal({
  showAddModel,
  setShowAddModel,
}: AddModelModalProps) {
  const router = useRouter();
  const [type, setType] = useState("");
  const [metrics, setMetrics] = useState<string>("");
  const [file, setFile] = useState<File | null>(null);

  if (!showAddModel) return null;

  const handleSubmit = async () => {
    if (!file) {
      alert("Selecione um arquivo");
      return;
    }
    const token = localStorage.getItem("access_token");
    if (!token) {
      router.push("/");
      return;
    }

    try {
      const formData = new FormData();
      formData.append("type", type);
      formData.append("metrics", metrics);
      formData.append("file", file);

      const res = await axios.post(
        "http://localhost:8000/api/model/add",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
            Authorization: `Bearer ${token}`,
          },
        }
      );

      console.log("Modelo cadastrado:", res.data);
      setShowAddModel(false);
      window.location.reload();
    } catch (err: any) {
      console.error(
        "Erro ao cadastrar modelo:",
        err.response?.data || err.message
      );
      if (err.response?.status === 401) {
        localStorage.removeItem("token");
        router.push("/");
        return;
      }
      alert("Erro ao cadastrar modelo");
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/40 flex items-center justify-center"
      onClick={() => setShowAddModel(false)}
    >
      <div
        className="w-full max-w-lg bg-white rounded-sm shadow-sm p-6"
        onClick={(e) => e.stopPropagation()}
      >
        <h3 className="text-lg font-semibold text-black mb-4">
          Cadastrar um novo modelo
        </h3>

        <div className="space-y-3">
          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Tipo do modelo</label>
            <input
              type="text"
              className="border rounded p-2 text-black"
              value={type}
              onChange={(e) => setType(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="flex items-center gap-2 text-sm text-gray-600">
              R² do Modelo
              <span className="relative group inline-flex">
                <RiQuestionLine
                  className="text-gray-400 hover:text-gray-600"
                  tabIndex={0} /* acessível por teclado */
                  aria-label="Ajuda explicando a métrica R²"
                />
                {/* Tooltip */}
                <span
                  className="
          pointer-events-none absolute left-6 top-1/2 -translate-y-1/2
          whitespace-nowrap rounded-lg bg-black/90 px-3 py-2 text-xs text-white shadow
          opacity-0 translate-x-2 transition
          group-hover:opacity-100 group-hover:translate-x-0
          group-focus-within:opacity-100 group-focus-within:translate-x-0
        "
                  role="tooltip"
                >
                  Coeficiente de determinação que mede a qualidade do modelo.
                  Valores entre 0 e 1, onde 1 indica ajuste perfeito.
                  {/* "setinha" do balão */}
                  <span className="absolute left-0 top-1/2 -translate-y-1/2 -translate-x-1.5 h-2 w-2 rotate-45 bg-black/90"></span>
                </span>
              </span>
            </label>

            <input
              type="number"
              min="0"
              max="1"
              step="0.01"
              className="border rounded p-2 text-black"
              value={metrics}
              onChange={(e) => setMetrics(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Arquivo do modelo</label>
            <input
              type="file"
              className="border rounded p-2 text-black file:mr-4 file:py-2 file:px-4
                file:rounded-full file:border-0
                file:text-sm file:font-semibold
                file:bg-blue-50 file:text-blue-700
                hover:file:bg-blue-100"
              onChange={(e) =>
                setFile(e.target.files ? e.target.files[0] : null)
              }
            />
          </div>
        </div>

        <div className="mt-6 flex justify-end gap-2">
          <button
            type="button"
            className="rounded border px-4 py-2 text-gray-700"
            onClick={() => setShowAddModel(false)}
          >
            Cancelar
          </button>
          <button
            type="button"
            className="rounded bg-[#FF4B4B] px-4 py-2 text-white"
            onClick={handleSubmit}
          >
            Adicionar
          </button>
        </div>
      </div>
    </div>
  );
}

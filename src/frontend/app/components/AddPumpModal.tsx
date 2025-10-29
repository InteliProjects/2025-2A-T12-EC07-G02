"use client"

import React, { useState } from "react"
import axios from "axios"
import { RiQuestionLine } from "react-icons/ri"

type AddPumpModalProps = {
  showAddPump: boolean;
  setShowAddPump: React.Dispatch<React.SetStateAction<boolean>>;
};

const regioes = [
  { id: 1, nome: "Norte" },
  { id: 2, nome: "Nordeste" },
  { id: 3, nome: "Centro-Oeste" },
  { id: 4, nome: "Sudeste" },
  { id: 5, nome: "Sul" },
];

export default function AddPumpModal({ showAddPump, setShowAddPump }: AddPumpModalProps) {
  const [code, setCode] = useState("")
  const [codeError, setCodeError] = useState("")
  const [location, setLocation] = useState("")
  const [contractor, setContractor] = useState("")
  const [meanTime, setMeanTime] = useState<string>("")
  const [regionId, setRegionId] = useState<number>(1)

  if (!showAddPump) return null;

  const handleCodeChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value

    if (/^\d*$/.test(value)) {
      setCode(value)
      setCodeError("")
    } else {
      setCodeError("O código deve conter apenas números")
    }
  }

  const handleSubmit = async () => {
    if (!code || codeError) {
      setCodeError("Por favor, insira apenas números no código");
      return;
    }

    const token = localStorage.getItem("access_token");
    if (!token) {
      alert("Sessão expirada. Faça login novamente.");
      window.location.href = "/";
      return;
    }

    try {
      const payload = {
        code,
        location,
        contractor,
        mean_time: meanTime ? parseFloat(meanTime) : null,
        region_id: regionId,
      };

      const res = await axios.post(
        "http://localhost:8000/api/machine/add",
        payload,
        {
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
        }
      );

      console.log("Bomba cadastrada:", res.data);
      setShowAddPump(false);
      window.location.reload();
    } catch (err: any) {
      console.error("Erro ao cadastrar bomba:", err.response?.data || err.message);
      if (err.response?.status === 401) {
        localStorage.removeItem("access_token");
        alert("Sessão expirada. Faça login novamente.");
        window.location.href = "/";
        return;
      }
      alert("Erro ao cadastrar bomba");
    }
  };


  return (
    <div
      className="fixed inset-0 z-50 bg-black/40 flex items-center justify-center"
      onClick={() => setShowAddPump(false)}
    >
      <div
        className="w-full max-w-lg bg-white rounded-sm shadow-sm p-6"
        onClick={(e) => e.stopPropagation()}
      >
        <h3 className="text-lg font-semibold text-black mb-4">
          Cadastrar uma nova bomba
        </h3>

        <div className="space-y-3">
          <div className="flex flex-col gap-1">
            <label className="flex items-center gap-2 text-sm text-gray-600">
              Código da bomba
              <span className="relative group inline-flex">
                <RiQuestionLine
                  className="text-gray-400 hover:text-gray-600"
                  tabIndex={0}
                  aria-label="Ajuda sobre o campo Código da bomba"
                />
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
                  Digite apenas o número do código. Ex.: para “ITU693SELE” digite apenas 693.
                  <span className="absolute left-0 top-1/2 -translate-y-1/2 -translate-x-1.5 h-2 w-2 rotate-45 bg-black/90"></span>
                </span>
              </span>
            </label>

            <input
              type="text"
              className={`border rounded p-2 text-black ${codeError ? "border-red-400 focus:border-red-400" : ""
                }`}
              value={code}
              onChange={handleCodeChange}
              placeholder="Ex: 693"
            />

            {codeError && (
              <span className="text-red-500 text-xs mt-1">{codeError}</span>
            )}
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Localização</label>
            <input
              type="text"
              className="border rounded p-2 text-black"
              value={location}
              onChange={(e) => setLocation(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Contratante</label>
            <input
              type="text"
              className="border rounded p-2 text-black"
              value={contractor}
              onChange={(e) => setContractor(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Região</label>
            <select
              className="border rounded p-2 text-black"
              value={regionId}
              onChange={(e) => setRegionId(Number(e.target.value))}
            >
              {regioes.map((regiao) => (
                <option key={regiao.id} value={regiao.id}>
                  {regiao.nome}
                </option>
              ))}
            </select>
          </div>

          {/* Tempo médio */}
          <div className="flex flex-col gap-1">
            <label className="flex items-center gap-2 text-sm text-gray-600">
              Tempo médio de operação em horas (opcional)
              <span className="relative group inline-flex">
                <RiQuestionLine
                  className="text-gray-400 hover:text-gray-600"
                  tabIndex={0}
                  aria-label="Ajuda sobre o campo Tempo médio"
                />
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
                  Informe quantas horas a bomba funciona em média por dia (0 a 24 horas).
                  <span className="absolute left-0 top-1/2 -translate-y-1/2 -translate-x-1.5 h-2 w-2 rotate-45 bg-black/90"></span>
                </span>
              </span>
            </label>

            <input
              type="number"
              min="0"
              max="24"
              step="0.1"
              className="border rounded p-2 text-black"
              value={meanTime}
              onChange={(e) => setMeanTime(e.target.value)}
            />
          </div>
        </div>

        <div className="mt-6 flex justify-end gap-2">
          <button
            type="button"
            className="rounded border px-4 py-2 text-gray-700"
            onClick={() => setShowAddPump(false)}
          >
            Cancelar
          </button>
          <button
            type="button"
            className="rounded bg-[#FF4B4B] px-4 py-2 text-white disabled:opacity-60"
            onClick={handleSubmit}
            disabled={!!codeError}
          >
            Adicionar
          </button>
        </div>
      </div>
    </div>
  )
}

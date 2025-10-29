"use client";

import React, { useState } from "react";
import axios from "axios";
import { useRouter } from "next/navigation";

type AddUserModalProps = {
  showAddUser: boolean;
  setShowAddUser: React.Dispatch<React.SetStateAction<boolean>>;
};

const cargos = [
  { id: 1, role: "admin" },
  { id: 2, role: "user" },
];

const regioes = [
  { id: 1, nome: "Norte" },
  { id: 2, nome: "Nordeste" },
  { id: 3, nome: "Centro-Oeste" },
  { id: 4, nome: "Sudeste" },
  { id: 5, nome: "Sul" },
];

export default function AddUserModal({
  showAddUser,
  setShowAddUser,
}: AddUserModalProps) {
  const router = useRouter();
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [roleId, setRoleId] = useState<number>(1);
  const [regionId, setRegionId] = useState<number>(1);

  if (!showAddUser) return null;

  const handleSubmit = async () => {
    const token = localStorage.getItem("access_token");
    if (!token) {
      router.push("/");
      return;
    }

    try {
      const payload = {
        name,
        email,
        password,
        role_id: roleId,
        region_id: regionId, 
      };

      const res = await axios.post(
        "http://localhost:8000/api/user/register",
        payload,
        {
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
        }
      );

      console.log("Usuário criado:", res.data);
      setShowAddUser(false);
      window.location.reload();
    } catch (err: any) {
      console.error(
        "Erro ao cadastrar usuário:",
        err.response?.data || err.message
      );
      if (err.response?.status === 401) {
        localStorage.removeItem("token");
        router.push("/");
        return;
      }
      alert("Erro ao cadastrar usuário");
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/40 flex items-center justify-center"
      onClick={() => setShowAddUser(false)}
    >
      {/* Caixa do modal */}
      <div
        className="w-full max-w-lg bg-white rounded-sm shadow-sm p-6"
        onClick={(e) => e.stopPropagation()}
      >
        <h3 className="text-lg font-semibold text-black mb-4">
          Cadastrar um novo usuário
        </h3>

        <div className="space-y-3">
          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Nome</label>
            <input
              type="text"
              className="border rounded p-2 text-black"
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Email</label>
            <input
              type="email"
              className="border rounded p-2 text-black"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Senha</label>
            <input
              type="password"
              className="border rounded p-2 text-black"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
            />
          </div>

          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Cargo</label>
            <select
              className="border rounded p-2 text-black"
              value={roleId}
              onChange={(e) => setRoleId(Number(e.target.value))}
            >
              {cargos.map((cargo) => (
                <option key={cargo.id} value={cargo.id}>
                  {cargo.role}
                </option>
              ))}
            </select>
          </div>

          {/* Região */}
          <div className="flex flex-col gap-1">
            <label className="text-sm text-gray-600">Região de atuação</label>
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
        </div>

        {/* Botões */}
        <div className="mt-6 flex justify-end gap-2">
          <button
            type="button"
            className="rounded border px-4 py-2 text-gray-700"
            onClick={() => setShowAddUser(false)}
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

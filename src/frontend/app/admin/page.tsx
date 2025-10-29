"use client";

import Sidebar from "../components/Sidebar";
import { FaUserCircle } from "react-icons/fa";
import { MdModeEdit, MdDelete } from "react-icons/md";
import { useState, useEffect } from "react";
import AddPumpModal from "../components/AddPumpModal";
import AddUserModal from "../components/AddUserModal";
import AddModelModal from "../components/AddModelModal";
import LinkModelPumpModal from "../components/LinkModelPumpModal";
import axios from "axios";
import { useRouter } from "next/navigation";

type Role = {
  id: number;
  role: string;
};

type User = {
  id: number;
  name: string;
  email: string;
  role: Role;
};

type Pump = {
  code: number;
  id: number;
  location: string;
  contractor: string;
  mean_time: number;
};

type Model = {
  id: number;
  type: string;
  metrics: number;
  path_model: string;
  timestamp: string;
};

function formatTimestamp(timestamp: string) {
  const date = new Date(timestamp);
  return date
    .toLocaleString("pt-BR", {
      day: "2-digit",
      month: "2-digit",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    })
    .replace(",", " -");
}

export default function Page() {
  const router = useRouter();
  const [showAddPump, setShowAddPump] = useState(false);
  const [showAddUser, setShowAddUser] = useState(false);
  const [showAddModel, setShowAddModel] = useState(false);
  const [showLinkModal, setShowLinkModal] = useState(false);

  const [activeTab, setActiveTab] = useState<"usuarios" | "modelos">("usuarios");
  const [users, setUsers] = useState<User[]>([]);
  const [pumps, setPumps] = useState<Pump[]>([]);
  const [models, setModels] = useState<Model[]>([]);
  const [loadingUsers, setLoadingUsers] = useState(true);
  const [loadingPumps, setLoadingPumps] = useState(true);
  const [loadingModels, setLoadingModels] = useState(true);
  const [usersError, setUsersError] = useState<string | null>(null);
  const [pumpsError, setPumpsError] = useState<string | null>(null);
  const [modelsError, setModelsError] = useState<string | null>(null);

  const user_role_id = localStorage.getItem("role_id");

  if (!user_role_id || user_role_id != "1") {
    router.push("/");
    return;
  }

  const handleDeleteModel = async (id: number) => {
    if (!confirm("Tem certeza que deseja excluir este modelo?")) return;

    try {
      await axios.delete(`http://localhost:8000/api/model/${id}`);
      setModels((prev) => prev.filter((m) => m.id !== id));
    } catch (err: any) {
      console.error("Erro ao deletar modelo:", err.response?.data || err.message);
      alert("Erro ao deletar modelo");
    }
  };

  const handleDeletePump = async (id: number) => {
    if (!confirm("Tem certeza que deseja excluir esta bomba?")) return;

    try {
      await axios.delete(`http://localhost:8000/api/machine/${id}`);
      setPumps((prev) => prev.filter((p) => p.id !== id));
    } catch (err: any) {
      console.error("Erro ao deletar bomba:", err.response?.data || err.message);
      alert("Erro ao deletar bomba");
    }
  };

  useEffect(() => {
    const fetchData = async () => {
      setLoadingUsers(true);
      setLoadingPumps(true);
      setLoadingModels(true);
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
        const [usersRes, pumpsRes, modelsRes] = await Promise.all([
          axios.get<User[]>("http://localhost:8000/api/user/all", { headers }),
          axios.get<Pump[]>("http://localhost:8000/api/machine/all", { headers }),
          axios.get<Model[]>("http://localhost:8000/api/model/all", { headers }),
        ]);

        setUsers(usersRes.data);
        setPumps(pumpsRes.data);
        setModels(modelsRes.data);
      } catch (err) {
        console.error("Erro ao buscar dados:", err);
        setUsersError("Erro ao carregar usuários.");
        setPumpsError("Erro ao carregar bombas.");
        setModelsError("Erro ao carregar modelos.");
      } finally {
        setLoadingUsers(false);
        setLoadingPumps(false);
        setLoadingModels(false);
      }
    };

    fetchData();
  }, []);

  return (
    <div className="bg-white min-h-screen">
      <Sidebar />

      {/* Título + botão de vincular */}
      <div className="flex justify-between items-center ml-[100px] p-20 pb-0">
        <div>
          <h2 className="text-2xl text-black font-semibold">Admin Dashboard</h2>
          <h3 className="text-lg text-gray-400">
            {activeTab === "usuarios"
              ? "Gerenciamento de usuários"
              : "Gerenciamento de modelos e bombas"}
          </h3>
        </div>

        {/* Botão de vincular (só aparece na aba modelos) */}
        {activeTab === "modelos" && (
          <button
            onClick={() => setShowLinkModal(true)}
            className="bg-[#FF4B4B] text-white px-6 py-2 rounded-md hover:bg-[#e13f3f] transition"
          >
            + Vincular modelo e bomba
          </button>
        )}
      </div>

      {/* Abas */}
      <div className="relative w-full max-w-3xl ml-[180px] mt-4">
        <div className="grid grid-cols-2">
          <button
            className={[
              "px-2 py-2 text-base font-semibold text-left transition-colors",
              activeTab === "usuarios"
                ? "text-slate-900"
                : "text-slate-400 hover:text-slate-600",
            ].join(" ")}
            onClick={() => setActiveTab("usuarios")}
          >
            Usuários
          </button>
          <button
            className={[
              "px-2 py-2 text-base font-semibold text-left transition-colors",
              activeTab === "modelos"
                ? "text-slate-900"
                : "text-slate-400 hover:text-slate-600",
            ].join(" ")}
            onClick={() => setActiveTab("modelos")}
          >
            Modelos e bombas
          </button>
        </div>
        <div className="absolute left-0 right-0 bottom-0 h-[2px] bg-slate-200" />
        <div
          className="absolute bottom-0 h-[3px] w-1/2 bg-slate-900 transition-transform duration-200"
          style={{
            transform:
              activeTab === "usuarios" ? "translateX(0%)" : "translateX(100%)",
          }}
        />
      </div>

      {/* Conteúdo principal */}
      {activeTab === "usuarios" ? (
        <main className="ml-[100px] p-20 text-gray-500">
          <div className="flex flex-col items-center w-full border rounded-lg shadow-sm p-8 min-h-[700px]">
            {/* Barra de pesquisa e botão */}
            <div className="flex justify-between w-full">
              <input
                placeholder="Search for..."
                className="w-[65%] text-black border rounded-md p-1"
              />
              <button
                className="bg-[#FF4B4B] w-[30%] rounded-sm text-white"
                onClick={() => setShowAddUser(true)}
              >
                + Adicionar usuário
              </button>
            </div>

            {/* Lista de usuários */}
            <div className="max-h-[500px] overflow-auto w-full mt-4">
              {loadingUsers && <p>Carregando...</p>}
              {usersError && <p className="text-red-600">{usersError}</p>}
              {!loadingUsers &&
                !usersError &&
                users.map((user) => (
                  <div
                    key={user.id}
                    className="mt-2 flex items-center justify-between border border-gray-300 rounded-sm p-2 text-gray-500"
                  >
                    <div className="flex items-center gap-2">
                      <FaUserCircle className="text-2xl" />
                      <p className="text-black">{user.name}</p>
                    </div>

                    <p className="text-sm">
                      Nível de permissão:{" "}
                      <span className="text-black">
                        {user.role?.role ?? "-"}
                      </span>
                    </p>

                    <div className="flex justify-around w-[10%]">
                      <MdModeEdit className="hover:text-black hover:scale-110 cursor-pointer" />
                      <MdDelete className="hover:text-black hover:scale-110 cursor-pointer" />
                    </div>
                  </div>
                ))}
            </div>

            {showAddUser && (
              <AddUserModal
                showAddUser={showAddUser}
                setShowAddUser={setShowAddUser}
              />
            )}
          </div>
        </main>
      ) : (
        <main className="grid grid-cols-2 justify-center ml-[100px] bg-white min-h-screen p-20 pb-10 pt-12 gap-12">
          {/* Bombas */}
          <div className="flex flex-col items-center w-full border rounded-lg shadow-sm p-8 min-h-[700px]">
            <div className="flex justify-between w-full">
              <input
                placeholder="Search for..."
                className="w-[65%] text-black border rounded-md p-1"
              />
              <button
                className="bg-[#FF4B4B] w-[30%] rounded-sm text-white"
                onClick={() => setShowAddPump(true)}
              >
                + Adicionar bomba
              </button>
            </div>

            <div className="max-h-[500px] overflow-scroll w-full text-black mt-4">
              {loadingPumps && <p>Carregando...</p>}
              {pumpsError && <p className="text-red-600">{pumpsError}</p>}
              {!loadingPumps &&
                !pumpsError &&
                pumps.map((pump) => (
                  <div
                    key={pump.id}
                    className="mt-2 flex justify-between items-center border border-gray-300 rounded-sm p-2 text-gray-500"
                  >
                    <p className="w-[20%]">{pump.code}</p>
                    <p className="w-[20%]">{pump.location}</p>
                    <p className="w-[30%]">{pump.contractor}</p>
                    <p className="w-[20%]">Tempo até a falha</p>
                    <div className="flex justify-around w-[10%]">
                      <MdModeEdit className="hover:text-black hover:scale-110" />
                      <MdDelete
                        className="hover:text-black hover:scale-110 cursor-pointer"
                        onClick={() => handleDeletePump(pump.id)}
                      />
                    </div>
                  </div>
                ))}
            </div>

            {showAddPump && (
              <AddPumpModal
                showAddPump={showAddPump}
                setShowAddPump={setShowAddPump}
              />
            )}
          </div>

          {/* Modelos */}
          <div className="flex flex-col items-center w-full border rounded-lg shadow-sm p-8 min-h-[700px]">
            <div className="flex justify-between w-full">
              <input
                placeholder="Search for..."
                className="w-[65%] text-black border rounded-md p-1"
              />
              <button
                className="bg-[#FF4B4B] w-[30%] rounded-sm text-white"
                onClick={() => setShowAddModel(true)}
              >
                + Adicionar modelo
              </button>
            </div>

            <div className="max-h-[500px] overflow-scroll w-full text-black mt-4">
              {loadingModels && <p>Carregando...</p>}
              {modelsError && <p className="text-red-600">{modelsError}</p>}
              {!loadingModels &&
                !modelsError &&
                models.map((model) => (
                  <div
                    key={model.id}
                    className="mt-2 flex justify-between items-center border border-gray-300 rounded-sm p-2 text-gray-500"
                  >
                    <p className="w-[30%]">
                      {formatTimestamp(model.timestamp)}
                    </p>
                    <p className="w-[30%]">{model.type}</p>
                    <p className="w-[30%]">R²: {model.metrics}</p>
                    <div className="flex justify-around w-[10%]">
                      <MdDelete
                        className="hover:text-black hover:scale-110 cursor-pointer"
                        onClick={() => handleDeleteModel(model.id)}
                      />
                    </div>
                  </div>
                ))}
            </div>

            {showAddModel && (
              <AddModelModal
                showAddModel={showAddModel}
                setShowAddModel={setShowAddModel}
              />
            )}
          </div>
        </main>
      )}

      {/* Modal de vincular */}
      {showLinkModal && (
        <LinkModelPumpModal
          showLinkModal={showLinkModal}
          setShowLinkModal={setShowLinkModal}
          pumps={pumps}
          models={models}
        />
      )}
    </div>
  );
}

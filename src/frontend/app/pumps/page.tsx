"use client"

import PumpCard from "../components/PumpCard"
import Sidebar from "../components/Sidebar"
import AddPumpModal from "../components/AddPumpModal"
import { useEffect, useState } from "react"
import axios from "axios"
import { useRouter } from "next/navigation"

type Pump = {
  id: number
  code: string
  location: string
  contractor: string
  mean_time: number
}

const image =
  "https://atlascopco.scene7.com/is/image/atlascopco/ITU-64S17+ELEresized?$landscape1600$&fmt=png-alpha&fit=stretch,1"

export default function PumpsPage() {
  const router = useRouter()
  const [pumps, setPumps] = useState<Pump[]>([])
  const [loadingPumps, setLoadingPumps] = useState(true)
  const [pumpsError, setPumpsError] = useState<string | null>(null)
  const [roleId, setRoleId] = useState<number | null>(null)
  const [showAddPump, setShowAddPump] = useState(false)

  useEffect(() => {
    const token = localStorage.getItem("access_token")
    const storedRole = localStorage.getItem("role_id")

    if (!token) {
      router.push("/")
      return
    }

    if (storedRole) setRoleId(Number(storedRole))

    const fetchPumps = async () => {
      try {
        setLoadingPumps(true)
        const headers = {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json",
        }

        const res = await axios.get<Pump[]>(
          "http://localhost:8000/api/machine/all",
          { headers }
        )

        setPumps(res.data)
      } catch (err: any) {
        console.error("Erro ao buscar bombas:", err)
        if (err.response?.status === 401) {
          localStorage.removeItem("access_token")
          router.push("/")
          return
        }
        setPumpsError("Não foi possível carregar as bombas.")
      } finally {
        setLoadingPumps(false)
      }
    }

    fetchPumps()
  }, [router])

  return (
    <div className="min-h-screen flex w-full bg-white">
      <Sidebar />

      <main className="flex flex-col w-full">
        <div className="flex items-center justify-between ml-[100px] pt-20 pr-20">
          <h1 className="text-3xl font-bold text-black">Motobombas</h1>

          {roleId === 1 && (
            <button
              onClick={() => setShowAddPump(true)}
              className="bg-[#FF4B4B] hover:bg-[#e13f3f] text-white font-medium px-4 py-2 rounded-md transition"
            >
              + Adicionar bomba
            </button>
          )}
        </div>

        <div className="ml-[100px] pl-42 pr-42 pt-12 pb-24 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {loadingPumps && (
            <p className="text-gray-500 col-span-full">Carregando bombas...</p>
          )}

          {pumpsError && (
            <p className="text-red-600 font-semibold col-span-full">
              {pumpsError}
            </p>
          )}

          {!loadingPumps && !pumpsError && pumps.length === 0 && (
            <p className="text-gray-500 col-span-full">
              Nenhuma bomba encontrada.
            </p>
          )}

          {!loadingPumps &&
            !pumpsError &&
            pumps.map((pump) => (
              <PumpCard
                key={pump.id}
                id={pump.id}
                image={image}
                code={pump.code}
                contractor={pump.contractor}
                location={pump.location}
              />
            ))}
        </div>
      </main>

      {showAddPump && (
        <AddPumpModal
          showAddPump={showAddPump}
          setShowAddPump={setShowAddPump}
        />
      )}
    </div>
  )
}

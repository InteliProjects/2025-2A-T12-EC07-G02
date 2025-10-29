"use client"

import Image from 'next/image'
import { useState, useCallback } from 'react'
import { useRouter } from 'next/navigation'
import logo from '../public/images/logo.png'

const API_URL = 'http://localhost:8000/api'

export default function Page() {
  const router = useRouter()

  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  // modal state
  const [mustChangePassword, setMustChangePassword] = useState(false)
  const [newPass, setNewPass] = useState('')
  const [confirmNewPass, setConfirmNewPass] = useState('')
  const [changing, setChanging] = useState(false)

  const [token, setToken] = useState(null)

  const handleLogin = useCallback(async () => {
    setError(null)

    if (!email || !password) {
      setError('Preencha e-mail e senha.')
      return
    }

    try {
      setLoading(true)
      const resp = await fetch(`${API_URL}/user/login`, {
        method: 'POST',
        headers: {
          'accept': 'application/json',
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      })

      if (!resp.ok) {
        const txt = await resp.text()
        throw new Error(txt || `Erro ${resp.status}`)
      }

      const data = await resp.json()

      // guarda token (opcional: usar cookies/httpOnly no backend)
      setToken(data.access_token)
      if (typeof window !== 'undefined') {
        localStorage.setItem('access_token', data.access_token)
        localStorage.setItem('token_type', data.token_type || 'bearer')
        localStorage.setItem('role_id', data.role_id)
        
      }

      if (data.must_change_password) {
        setMustChangePassword(true)
      } else {
        router.push('/pumps')
      }
    } catch (e) {
      setError('Não foi possível entrar. Verifique as credenciais.')
      console.error(e)
    } finally {
      setLoading(false)
    }
  }, [email, password, router])

  const handleChangePassword = useCallback(async () => {
    setError(null)

    if (!newPass || newPass.length < 6) {
      setError('A nova senha deve ter pelo menos 6 caracteres.')
      return
    }
    if (newPass !== confirmNewPass) {
      setError('As senhas não coincidem.')
      return
    }
    if (!token) {
      setError('Token ausente. Faça login novamente.')
      return
    }

    try {
      setChanging(true)
      const resp = await fetch(`${API_URL}/user/change-password`, {
        method: 'POST',
        headers: {
          'accept': 'application/json',
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify({ password: newPass }),
      })

      if (!resp.ok) {
        const txt = await resp.text()
        throw new Error(txt || `Erro ${resp.status}`)
      }

      // sucesso: fecha modal e segue pro app
      setMustChangePassword(false)
      router.push('/pumps')
    } catch (e) {
      setError('Não foi possível trocar a senha. Tente novamente.')
      console.error(e)
    } finally {
      setChanging(false)
    }
  }, [newPass, confirmNewPass, token, router])

  const onKeyDown = (e) => {
    if (e.key === 'Enter') handleLogin()
  }

  return (
    <div className='flex flex-col w-screen h-screen items-center justify-around bg-[#0e0a1a]'>
      <Image
        src={logo}
        alt='Logo do grupo datampumps'
        width={220}
        height={220}
        priority
      />

      <div className='flex flex-col w-full max-w-xl bg-[#1E192E] text-white p-8 rounded-lg mb-16 shadow-lg'>
        <h3 className='text-2xl font-semibold'>Fazer login</h3>

        {error && (
          <div className='mt-4 rounded-md bg-red-500/10 border border-red-500 px-3 py-2 text-sm'>
            {error}
          </div>
        )}

        <label className='mt-4 text-sm'>Email</label>
        <input
          type='email'
          className='bg-white rounded-md text-black px-3 py-2 outline-none'
          value={email}
          onChange={e => setEmail(e.target.value)}
          onKeyDown={onKeyDown}
          autoComplete='email'
        />

        <label className='mt-4 text-sm'>Senha</label>
        <input
          type='password'
          className='bg-white rounded-md text-black px-3 py-2 outline-none'
          value={password}
          onChange={e => setPassword(e.target.value)}
          onKeyDown={onKeyDown}
          autoComplete='current-password'
        />

        <button
          className='mt-6 bg-[#FF4B4B] rounded-lg px-4 py-2 font-medium disabled:opacity-60'
          onClick={handleLogin}
          disabled={loading}
        >
          {loading ? 'Entrando…' : 'Fazer login'}
        </button>
      </div>

      {mustChangePassword && (
        <div className='fixed inset-0 bg-black/50 flex items-center justify-center z-50'>
          <div className='w-full max-w-lg bg-white rounded-xl p-6 text-black'>
            <h4 className='text-xl font-semibold'>Definir nova senha</h4>
            <p className='text-sm text-gray-600 mt-1'>
              Por segurança, é necessário atualizar sua senha antes de continuar. Defina uma nova senha com no mínimo 6 caracteres.
            </p>

            <label className='mt-4 block text-sm'>Nova senha</label>
            <input
              type='password'
              className='w-full bg-gray-100 rounded-md px-3 py-2 outline-none'
              value={newPass}
              onChange={e => setNewPass(e.target.value)}
              autoComplete='new-password'
            />

            <label className='mt-3 block text-sm'>Confirmar nova senha</label>
            <input
              type='password'
              className='w-full bg-gray-100 rounded-md px-3 py-2 outline-none'
              value={confirmNewPass}
              onChange={e => setConfirmNewPass(e.target.value)}
              autoComplete='new-password'
            />

            {error && (
              <div className='mt-3 rounded-md bg-red-500/10 border border-red-500 px-3 py-2 text-sm text-red-700'>
                {error}
              </div>
            )}

            <div className='mt-5 flex items-center gap-3'>
              <button
                className='bg-[#1E192E] text-white rounded-lg px-4 py-2 disabled:opacity-60'
                onClick={handleChangePassword}
                disabled={changing}
              >
                {changing ? 'Salvando…' : 'Salvar e continuar'}
              </button>
              <button
                className='px-4 py-2 rounded-lg border'
                onClick={() => {
                  setMustChangePassword(false)
                  setToken(null)
                  if (typeof window !== 'undefined') {
                    localStorage.removeItem('access_token')
                    localStorage.removeItem('token_type')
                  }
                }}
              >
                Cancelar
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
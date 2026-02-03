export interface User {
  id: string
  username: string
  email: string
  first_name?: string
  last_name?: string
  phone?: string
  avatar?: string
  bio?: string
  created_at: string
}

export interface LoginForm {
  email: string
  password: string
}

export interface RegisterForm {
  username: string
  email: string
  password: string
  password_confirm: string
  first_name?: string
  last_name?: string
}
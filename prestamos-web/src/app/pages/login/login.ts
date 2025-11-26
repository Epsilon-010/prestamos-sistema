import { Component } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { Router } from '@angular/router';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './login.html',
  styleUrls: ['./login.css'],
})
export class LoginComponent {
  username = '';

  constructor(private router: Router) {}

  async login() {
    if (!this.username.trim()) return;

    const response = await fetch(`http://localhost:8000/users/rol?user_name=${this.username}`);
    const data = await response.json();

    const rol = data.rol;

    if (rol === 'admin') {
      localStorage.setItem('user_name', this.username);
      this.router.navigate(['/admin/home']);
      return;
    }

    if (rol === 'user') {
      localStorage.setItem('user_name', this.username);
      this.router.navigate(['/user/solicitudes']);
      return;
    }

    alert("Rol inválido");
  }
}

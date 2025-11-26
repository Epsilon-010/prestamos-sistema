import { Routes } from '@angular/router';
import { AdminHome } from './pages/admin/home/home';
import { Layout } from './pages/admin/layout/layout';
import { Objetos } from './pages/admin/objetos/objetos';
import { Solicitudes } from './pages/admin/solicitudes/solicitudes';
import { Inventario } from './pages/admin/inventario/inventario';
import { UserHomeComponent } from './pages/user/user-home/user-home';
import { LayoutUser } from './pages/user/layout/layout';
import { Articulos } from './pages/user/articulos/articulos';
import { Monitoring } from './pages/user/monitoring/monitoring';
import { LoginComponent } from './pages/login/login';
import { SolicitudesUser } from './pages/user/solicitudes/solicitudes';

export const routes: Routes = [
  {
    path: 'admin',
    component: Layout,
    children: [
      { path: 'home', component: AdminHome },
      { path: 'inventario', component: Inventario },
      { path: 'objetos', component: Objetos },
      { path: 'solicitudes', component: Solicitudes },
      { path: '', redirectTo: 'home', pathMatch: 'full' }
    ]
  },
  { path: 'login', component: LoginComponent },
  {
    path: 'user',
    component: LayoutUser,
    children: [
      { path: 'solicitudes', component: SolicitudesUser },
      { path: 'articulo', component: Articulos },
      { path: 'monitoring', component: Monitoring },
      { path: '', redirectTo: 'home', pathMatch: 'full' }
    ]
  },
  { path: '', redirectTo: 'login', pathMatch: 'full' },
  { path: '**', redirectTo: 'login', pathMatch: 'full' }
];



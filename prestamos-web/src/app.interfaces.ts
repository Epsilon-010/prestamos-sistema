export interface Admin{
    id: number;
    name: string;
    email: string;
    password: string;
}

export interface Category{
    id: number;
    admin_id: number;
    name: string;
    description: string;
}

export interface Object{
    id: number;
    category_id: number;
    name: string;
    description: string;
    available: boolean;
    imgage_url: string;
}

export interface Inventory{
    id: number;
    object_id: number;
    status: string;
}

export interface Log{
    id: number;
    inventory_id: number;
    student_id: string;
    admin_id: number;
    borrow_date: Date;
    return_date: Date;
    status: string;
    ammount: number;
}

export interface Report{
    id: number;
    inventory_id: number;
    description: string;
    ammount: number;
    date: Date;
}

export interface Strike{
    id: number;
    student_id: string;
    inverntory_id: number;
    description: string;
    date: Date;
}


